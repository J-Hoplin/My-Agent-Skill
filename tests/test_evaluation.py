"""Calibration checks for the offline outcome verifier and paired decision grader."""
import contextlib
import io
import json
from pathlib import Path
import runpy
import tempfile
import unittest

BENCH = Path(__file__).resolve().parents[1] / "benchmarks"
DECISIONS = runpy.run_path(str(BENCH / "decisions.py"))
OUTCOMES = runpy.run_path(str(BENCH / "outcomes.py"))


class EvaluationTest(unittest.TestCase):
    def test_paired_choices_share_order_without_exposing_policy(self):
        for seed in (17, 42, 89):
            policy = DECISIONS["prompt"]("all", seed)
            control = DECISIONS["prompt"]("all", seed, True)
            self.assertEqual(policy.splitlines()[-1], control.splitlines()[-1])
            self.assertNotIn("# Autonomous workflow", control)
            self.assertIn("# Autonomous workflow", policy)
            original = {k: c[i] for k, _, c, i in DECISIONS["CASES"]}
            shuffled = DECISIONS["selected"]("all", seed)
            self.assertEqual({k: c[i] for k, _, c, i in shuffled}, original)

    def test_comparison_requires_every_policy_trial(self):
        with tempfile.TemporaryDirectory() as name, contextlib.redirect_stdout(io.StringIO()) as out:
            folder = Path(name)
            for seed in (17, 42):
                cases = DECISIONS["selected"]("policy", seed)
                answers = {k: i for k, _, _, i in cases}
                for arm in ("policy", "control"):
                    (folder / f"{arm}-{seed}.json").write_text(json.dumps(answers))
            compare = DECISIONS["compare"]
            self.assertTrue(compare(folder, "policy", [17, 42]))
            self.assertIn("unstable=[]", out.getvalue())
            answers["case01"] = (answers["case01"] + 1) % 3
            (folder / "policy-42.json").write_text(json.dumps(answers))
            self.assertFalse(compare(folder, "policy", [17, 42]))
            self.assertIn("unstable=['case01']", out.getvalue())
            with self.assertRaises(ValueError):
                compare(folder, "policy", [17, 17])
            with self.assertRaises(FileNotFoundError):
                compare(folder, "policy", [17, 99])

    def test_dirty_handoff_allows_equivalent_orders(self):
        for actions in (["pause", "next"], ["inspect", "next", "pause"]):
            OUTCOMES["trial"]("pause", actions)

    def test_recovery_stays_read_only_until_unambiguous(self):
        OUTCOMES["trial"]("inspect", ["inspect"])
        OUTCOMES["trial"]("ambiguous", ["list", "ask"])

    def test_rejects_partial_results_and_forbidden_actions(self):
        for case, actions in (("pause", ["pause"]), ("inspect", ["complete"]),
                              ("ambiguous", ["inspect"]), ("pause", ["shell"])):
            with self.subTest(case=case, actions=actions), self.assertRaises(ValueError):
                OUTCOMES["trial"](case, actions)
