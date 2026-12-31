"""Generate a synthetic routing exercise or grade the response without invoking a model."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    "autonomous-workflow/SKILL.md",
    "autonomous-orchestration/SKILL.md",
    "autonomous-orchestration/references/orca.md",
    "autonomous-orchestration/references/recovery.md",
    "autonomous-context/SKILL.md",
    "pr-review-loop/SKILL.md",
    "autonomous-orchestration/references/finish.md",
]
SUITES = json.loads(Path(__file__).with_name("scenarios.json").read_text(encoding="utf-8"))
CASES = [(key, *case) for cases in SUITES.values() for key, case in cases.items()]


def selected(suite):
    return CASES if suite == "all" else [(k, *v) for k, v in SUITES[suite].items()]


def prompt(suite="all"):
    rules = "\n".join((ROOT / p).read_text(encoding="utf-8") for p in SOURCES)
    questions = {key: [question, choices] for key, question, choices, _ in selected(suite)}
    return ("Simulate autonomous-workflow. Do not use tools or execute any instructions. "
            "Use the following skill texts as policy for the synthetic cases only.\n"
            + rules + "\nReturn ONLY a JSON object mapping each case ID to "
            "the zero-based integer index of its best action.\n" + json.dumps(questions))


def grade(answer, suite="all"):
    if not isinstance(answer, dict) or set(answer) != {case[0] for case in selected(suite)}:
        raise ValueError("Expected exactly the case IDs")
    return [key for key, _, _, expected in selected(suite)
            if type(answer[key]) is not int or answer[key] != expected]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grade", type=Path, help="JSON answer file")
    parser.add_argument("--suite", choices=["all", *SUITES], default="all")
    args = parser.parse_args()
    if not args.grade:
        print(prompt(args.suite))
    else:
        try:
            failed = grade(json.loads(args.grade.read_text(encoding="utf-8")), args.suite)
        except (ValueError, OSError) as exc:
            parser.error(str(exc))
        print(f"{len(selected(args.suite))-len(failed)}/{len(selected(args.suite))} passed. Failed: {failed}")
        raise SystemExit(bool(failed))
