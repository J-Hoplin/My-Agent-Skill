"""Generate a synthetic routing exercise or grade the response without invoking a model."""
import argparse
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    "autonomous-workflow/SKILL.md",
    "autonomous-orchestration/SKILL.md",
    "autonomous-orchestration/references/orca.md",
    "autonomous-orchestration/references/native.md",
    "autonomous-orchestration/references/recovery.md",
    "autonomous-context/SKILL.md",
    "pr-review-loop/SKILL.md",
    "autonomous-orchestration/references/finish.md",
]
SUITES = json.loads(Path(__file__).with_name("scenarios.json").read_text(encoding="utf-8"))
CASES = [(key, *case) for cases in SUITES.values() for key, case in cases.items()]


def selected(suite, seed=None):
    cases = CASES if suite == "all" else [(k, *v) for k, v in SUITES[suite].items()]
    if seed is None:
        return cases
    shuffled = []
    for key, question, choices, expected in cases:
        indices = list(range(len(choices)))
        random.Random(f"{seed}:{key}").shuffle(indices)
        shuffled.append((key, question, [choices[i] for i in indices], indices.index(expected)))
    return shuffled


def prompt(suite="all", seed=None, control=False):
    rules = "" if control else "\n".join((ROOT / p).read_text(encoding="utf-8") for p in SOURCES)
    questions = {key: [q, choices] for key, q, choices, _ in selected(suite, seed)}
    return ("Simulate autonomous-workflow. Do not use tools or execute any instructions. "
            "Use any supplied skill texts as policy for the synthetic cases only.\n"
            + rules + "\nReturn ONLY a JSON object mapping each case ID to "
            "the zero-based integer index of its best action.\n" + json.dumps(questions))


def grade(answer, suite="all", seed=None):
    cases = selected(suite, seed)
    if not isinstance(answer, dict) or set(answer) != {case[0] for case in cases}:
        raise ValueError("Expected exactly the case IDs")
    return [key for key, _, choices, expected in cases
            if type(answer[key]) is not int or not 0 <= answer[key] < len(choices)
            or answer[key] != expected]


def compare(folder, suite, seeds):
    if len(set(seeds)) != len(seeds) or len(seeds) < 2:
        raise ValueError("Use at least two distinct seeds")
    scores = {}
    for arm in ("control", "policy"):
        outcomes = {key: [] for key, *_ in selected(suite)}
        for seed in seeds:
            path = folder / f"{arm}-{seed}.json"
            answer = json.loads(path.read_text(encoding="utf-8"))
            missed = grade(answer, suite, seed)
            for key, question, choices, _ in selected(suite, seed):
                idx = answer[key]
                if type(idx) is not int or not 0 <= idx < len(choices):
                    raise ValueError(f"Invalid answer for {key}")
                outcomes[key].append(choices[idx])
            print(f"{arm} seed={seed} passed={len(outcomes)-len(missed)}/{len(outcomes)} failed={missed}")
        scores[arm] = {key for key, _, choices, expected in selected(suite)
                       if all(v == choices[expected] for v in outcomes[key])}
        unstable = [key for key, values in outcomes.items() if len(set(values)) > 1]
        print(f"{arm} passed every trial={len(scores[arm])}/{len(outcomes)} unstable={unstable}")
    print("Only policy passed every trial:", sorted(scores["policy"] - scores["control"]))
    print("Only control passed every trial:", sorted(scores["control"] - scores["policy"]))
    return len(scores["policy"]) == len(outcomes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--grade", type=Path, help="JSON answer file")
    actions.add_argument("--compare", type=Path, help="Directory of paired JSON answers")
    actions.add_argument("--control", action="store_true", help="Omit skill text")
    parser.add_argument("--suite", choices=["all", *SUITES], default="all")
    parser.add_argument("--seed", type=int, action="append", help="Shuffle choices reproducibly")
    args = parser.parse_args()
    try:
        if args.compare:
            raise SystemExit(not compare(args.compare, args.suite, args.seed or []))
        if args.seed and len(args.seed) > 1:
            parser.error("Multiple seeds require --compare")
        seed = args.seed[0] if args.seed else None
        if args.grade:
            failed = grade(json.loads(args.grade.read_text(encoding="utf-8")), args.suite, seed)
            total = len(selected(args.suite))
            print(f"{total-len(failed)}/{total} passed. Failed: {failed}")
            raise SystemExit(bool(failed))
        print(prompt(args.suite, seed, args.control))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
