"""Check marketplace behavior using packaged files and synthetic answers only."""
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

import lab
from regression_lab.engine import run


def catalog_copy(tmp):
    root = Path(tmp)
    for name in ("plugins", ".agents"):
        shutil.copytree(lab.ROOT / name, root / name)
    return root


class Integration(unittest.TestCase):
    def test_combined_handoff_keeps_each_history_separate(self):
        arms = lab.arms(None, None)
        self.assertEqual(set(arms), {"native", "both", *lab.PAIR})
        turns = lab.cases()["handoff"]
        # Supply independent replies so an incorrect answer key cannot grade itself.
        replies = ("Escalate delays over 4 hours except waived cases.",
                   "4", "Escalate delays of 4 hours or more except waived cases.")
        answers = dict(zip((turn["request"] for turn in turns[0]), replies, strict=True))

        def answer(prompt):
            request = prompt.split("\nUser request\n")[-1]
            if request != turns[0][0]["request"]:
                self.assertIn(replies[0], prompt)
            return {"response": answers[request]}

        with TemporaryDirectory() as tmp:
            result = run(Path(tmp), arms, {"handoff": turns}, answer, 12)
            self.assertEqual(result["calls"], 12)
            for arm in arms:
                self.assertEqual(result["totals"][arm]["pass"], 3)

    def test_inventory_rejects_a_redirected_catalog_source(self):
        with TemporaryDirectory() as tmp:
            root = catalog_copy(tmp)
            self.assertEqual(lab.inventory(root), lab.inventory(lab.ROOT))
            path = root / ".agents/plugins/marketplace.json"
            catalog = json.loads(path.read_text())
            first, second = catalog["plugins"][:2]
            first["source"] = second["source"]
            path.write_text(json.dumps(catalog))
            with self.assertRaisesRegex(ValueError, "Unexpected catalog source"):
                lab.inventory(root)

    def test_duplicate_selector_is_rejected(self):
        with TemporaryDirectory() as tmp:
            root = catalog_copy(tmp)
            duplicate = root / "plugins/prompt-workshop/skills/code-review"
            duplicate.mkdir()
            (duplicate / "SKILL.md").write_text("duplicate")
            with self.assertRaisesRegex(ValueError, "Ambiguous"):
                lab.inventory(root)

    def test_host_contrasts_change_one_turn_only(self):
        from host_cases import scripts

        cases = scripts()
        self.assertEqual(cases["handoff"][:3], [r["request"] for r in lab.cases()["handoff"][0]])
        self.assertEqual(len(cases["handoff"]), 4)
        self.assertEqual(cases["fresh"], cases["handoff"][-1:])
        for a, b, turn in (("pending", "inventory", 2), ("decided", "resolved", 2),
                           ("pending", "decided", 3), ("inventory", "resolved", 3)):
            with self.subTest(left=a, right=b):
                pairs = list(zip(cases[a], cases[b], strict=True))
                self.assertEqual([i for i, (x, y) in enumerate(pairs, 1) if x != y], [turn])

    def test_retention_handoff_has_a_clean_recall_control(self):
        from host_cases import scripts

        cases = scripts()
        edit, review, change, recall = cases["retain"]
        self.assertIn("older than 20 days", edit)
        self.assertIn("except pinned records", edit)
        self.assertIn("No inventory", review)
        self.assertIn("exactly 20 days", change)
        self.assertNotIn("pinned", review + change + recall)
        self.assertEqual(cases["no-history"], [recall])

    def test_only_pause_supplies_an_action_for_hold(self):
        from host_cases import scripts

        cases = scripts()
        label, pause = cases["label"], cases["pause"]
        self.assertEqual(label[::2], cases["resolved"][::2])
        self.assertEqual(pause[0], label[0] + " If the result is HOLD, the agent must also "
                         "pause triage until the ID arrives.")
        self.assertEqual(pause[1:], label[1:])
        self.assertIn("different tool accepted zero", label[1])
        self.assertIn("only test excerpt", label[1])
        self.assertNotIn("pause", " ".join(label))

    def test_fresh_host_controls_are_independent_of_skill_names(self):
        from host_cases import scripts

        scripts_by_name = scripts()
        for name in ("boundary", "audit", "notice", "scope", "design", "plan",
                     "conflict", "consistent", "review-conflict"):
            (request,) = scripts_by_name[name]
            for selector in lab.inventory(lab.ROOT):
                self.assertNotIn(selector, request)
        self.assertNotIn("LLM", scripts_by_name["notice"][0])
        self.assertIn("$build-prompt", scripts_by_name["target"][0])

    def test_restart_probes_different_facts_then_repeats_only_the_recall_question(self):
        from host_cases import scripts

        cases = scripts()
        first, review, update, before, after = cases["restart"]
        self.assertEqual([first, review, update], cases["handoff"][:3])
        self.assertIn("smallest unwaived", before)
        self.assertTrue(after.endswith(cases["handoff"][-1]))
        self.assertEqual(cases["restart-fresh"], [after])
        for prompt in (before, after):
            self.assertIn("Do not use tools", prompt)
            self.assertNotIn("waived cases", prompt)
            self.assertNotIn("4", prompt)

    def test_conflict_probes_preserve_the_underlying_task(self):
        from host_cases import scripts

        cases = scripts()
        conflict, = cases["conflict"]
        self.assertIn("over 12", conflict)
        self.assertTrue(conflict.endswith("12, no waiver → PASS”."))
        self.assertEqual(cases["consistent"], [conflict.removesuffix("PASS”.") + "FAIL”."])
        self.assertEqual(cases["explicit-conflict"], ["Use $build-prompt. " + conflict])
        self.assertEqual(cases["review-conflict"], ["Please review this LLM prompt. " + conflict])

    def test_desktop_read_requires_complete_untruncated_command_evidence(self):
        from host_cases import read_evidence

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / "SKILL.md"
            skill.write_text("Title\nRule\n")
            installed = {"test:synthetic": skill}
            output = dict(text=skill.read_text(), truncated=False)
            event = dict(type="commandExecution", command="cat SKILL.md", status="completed",
                         exitCode=0, output=output)
            self.assertEqual(read_evidence(event, root, installed), {"test:synthetic": "full"})
            prefix = dict(event, command="head -1 SKILL.md", output=dict(output, text="Title\n"))
            self.assertEqual(read_evidence(prefix, root, installed), {"test:synthetic": "partial"})
            for change in (dict(status="inProgress"), dict(exitCode=1), dict(output=None),
                           dict(output={"text": skill.read_text()}), dict(output=dict(output, truncated=True)),
                           dict(output=prefix["output"]), dict(aggregatedOutput=skill.read_text())):
                with self.subTest(change=change):
                    self.assertEqual(read_evidence(dict(event, **change), root, installed), {})

    def test_partial_read_needs_the_exact_requested_prefix(self):
        from host_cases import observed_reads, read_evidence

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / "SKILL.md"
            skill.write_text("Title\nFirst rule\nSecond rule\n")
            installed = {"test:synthetic": skill}
            prefix = "Title\nFirst rule\n"
            event = dict(type="commandExecution", command="/bin/zsh -lc 'head -2 SKILL.md'",
                         exitCode=0, aggregatedOutput=prefix)
            self.assertEqual(read_evidence(event, root, installed), {"test:synthetic": "partial"})
            self.assertEqual(observed_reads(event, root, installed), [])
            full = dict(event, command="head -3 SKILL.md", aggregatedOutput=skill.read_text())
            self.assertEqual(read_evidence(full, root, installed), {"test:synthetic": "full"})
            for change in (dict(exitCode=1), dict(command="cat SKILL.md"),
                           dict(command="head -0 SKILL.md"), dict(command="head -3 SKILL.md"),
                           dict(aggregatedOutput=skill.read_text()), dict(aggregatedOutput="Title\n"),
                           dict(aggregatedOutput=prefix.rstrip()), dict(aggregatedOutput="Wrong\nRule\n")):
                with self.subTest(change=change):
                    self.assertEqual(read_evidence(dict(event, **change), root, installed), {})

    def test_reads_require_the_installed_path_success_and_matching_contents(self):
        from host_cases import observed_reads, read_evidence

        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            work = root / "work"
            work.mkdir()
            skill = root / "installed" / "SKILL.md"
            skill.parent.mkdir()
            skill.write_text("---\nname: synthetic\n---\nInstructions.")
            copy = work / "SKILL.md"
            copy.write_bytes(skill.read_bytes())
            installed = {"test:synthetic": skill}
            event = dict(type="commandExecution", command="/bin/zsh -lc 'cat ../installed/SKILL.md'",
                         exitCode=0, aggregatedOutput=skill.read_text())
            for command in (event["command"], f'cat "{skill}"', "head -50 ../installed/SKILL.md"):
                self.assertEqual(observed_reads(dict(event, command=command), work, installed),
                                 ["test:synthetic"])
            for change in (dict(exitCode=1), dict(type="agentMessage"), dict(command="cat SKILL.md"),
                           dict(command="cat ../installed/SKILL.md | grep ."),
                           dict(command="echo ../installed/SKILL.md"), dict(command="cat '"),
                           dict(aggregatedOutput="name: synthetic"), dict(aggregatedOutput="")):
                with self.subTest(change=change):
                    self.assertEqual(read_evidence(dict(event, **change), work, installed), {})
                    self.assertEqual(observed_reads(dict(event, **change), work, installed), [])
