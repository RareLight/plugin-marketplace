"""Check marketplace behavior using packaged files and synthetic answers only."""
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

import lab
from regression_lab.engine import run


class Integration(unittest.TestCase):
    def test_combined_handoff_keeps_each_history_separate(self):
        arms = lab.arms(None, None)
        self.assertEqual(set(arms), {"native", "both", *lab.PAIR})
        turns = lab.cases()["handoff"]
        answers = {turn["request"]: turn["exact_answer"] for turn in turns[0]}

        def answer(prompt):
            request = prompt.split("\nUser request\n")[-1]
            if request != turns[0][0]["request"]:
                self.assertIn(turns[0][0]["exact_answer"], prompt)
            return {"response": answers[request]}

        with TemporaryDirectory() as tmp:
            result = run(Path(tmp), arms, {"handoff": turns}, answer, 12)
            self.assertEqual((result["calls"], result["failures"]), (12, 0))

    def test_duplicate_selector_is_rejected(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("plugins", ".agents"):
                shutil.copytree(lab.ROOT / name, root / name)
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
        for a, b, turn in (("pending", "inventory", 2), ("decided", "resolved", 2),
                           ("pending", "decided", 3), ("inventory", "resolved", 3)):
            with self.subTest(left=a, right=b):
                pairs = list(zip(cases[a], cases[b], strict=True))
                self.assertEqual([i for i, (x, y) in enumerate(pairs, 1) if x != y], [turn])

    def test_fresh_host_controls_are_independent_of_skill_names(self):
        from host_cases import scripts

        scripts_by_name = scripts()
        for name in ("boundary", "audit", "notice", "scope", "design", "plan"):
            (request,) = scripts_by_name[name]
            for selector in lab.inventory(lab.ROOT):
                self.assertNotIn(selector, request)
        self.assertNotIn("LLM", scripts_by_name["notice"][0])
        self.assertIn("$build-prompt", scripts_by_name["target"][0])

    def test_reads_require_the_installed_path_success_and_matching_contents(self):
        from host_cases import observed_reads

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
                           dict(command="echo ../installed/SKILL.md"), dict(command="cat '"),
                           dict(aggregatedOutput="name: synthetic"), dict(aggregatedOutput="")):
                with self.subTest(change=change):
                    self.assertEqual(observed_reads(dict(event, **change), work, installed), [])
