"""Repository-level invariants. No credentials, model calls or external installations."""
import json
from pathlib import Path
import re
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
BUDGETS = json.loads((ROOT / "benchmarks/budgets.json").read_text())
REQUIRED = {
    "autonomous-context", "autonomous-discovery", "autonomous-optimize",
    "autonomous-orchestration", "autonomous-planning", "autonomous-workflow",
    "create-pr", "datadog-root-cause-analysis", "github-issue-agent",
    "hoplin-prd-writer", "pr-review-loop", "share-note-writer",
    "ux-improvement-workflow",
}


class HarnessTest(unittest.TestCase):
    def test_catalog_and_local_links(self):
        catalog = {p.parent.name: p for p in ROOT.glob("*/SKILL.md")}
        self.assertTrue(REQUIRED <= catalog.keys(), REQUIRED - catalog.keys())
        readme = ROOT / "Readme.md"
        pages = [readme, ROOT / "AGENTS.md", ROOT / "benchmarks/README.md"]
        for name, skill in catalog.items():
            header, body = skill.read_text(encoding="utf-8").split("---\n", 2)[1:]
            fields = dict(line.split(": ", 1) for line in header.splitlines()
                          if not line.startswith(" ") and ": " in line)
            self.assertEqual(fields["name"].strip('"'), name)
            self.assertTrue(fields["description"].strip(' "'))
            self.assertTrue(body.strip())
            self.assertIn(f"]({name}/SKILL.md)", readme.read_text(encoding="utf-8"))
            pages.extend(skill.parent.rglob("*.md"))
        for page in pages:
            links = re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", page.read_text(encoding="utf-8"))
            for link in links:
                path = link.partition("#")[0]
                if path and ":" not in path:
                    self.assertTrue((page.parent / path).is_file(), f"{page.name}: {link}")

    def test_skill_loading_budgets(self):
        sizes = {p.parent.name: len(p.read_bytes()) for p in ROOT.glob("*/SKILL.md")}
        entry = sizes["autonomous-workflow"] + sizes["autonomous-orchestration"]
        print(f"catalog bytes={sum(sizes.values())} workflow entry bytes={entry}")
        self.assertLessEqual(entry, BUDGETS["workflow_entry_bytes"])
        self.assertLessEqual(sum(sizes.values()), BUDGETS["skill_bytes"])

    def test_decision_grader_rejects_missing_and_wrong_answers(self):
        module = runpy.run_path(str(ROOT / "benchmarks/decisions.py"))
        grade = module["grade"]
        cases = module["CASES"]
        answers = {case[0]: case[-1] for case in cases}
        self.assertEqual(len(answers), len(cases))
        self.assertEqual(grade(answers), [])
        for suite, group in module["SUITES"].items():
            subset = {k: answers[k] for k in group}
            self.assertEqual(grade(subset, suite), [])
            prompt = module["prompt"](suite)
            questions = json.loads(prompt.splitlines()[-1])
            self.assertEqual(questions, {k: v[:2] for k, v in group.items()})
        self.assertIn("approval", module["prompt"]())
        for key, _, choices, expected in cases:
            self.assertIn(expected, range(len(choices)))
            wrong = dict(answers, **{key: (expected + 1) % len(choices)})
            self.assertEqual(grade(wrong), [key])
        with self.assertRaises(ValueError):
            grade({})
