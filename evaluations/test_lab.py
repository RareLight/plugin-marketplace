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
