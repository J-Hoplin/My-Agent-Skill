#!/usr/bin/env python3
"""Screen paired measurements of one metric under a single workload."""
import argparse
import csv
import math
import statistics
import sys

FIELDS = (
    "pair", "before", "after", "work_before", "work_after",
    "errors_before", "errors_after", "outputs_match", "guards_ok",
)


def read_pairs(stream):
    reader = csv.DictReader(stream)
    if not reader.fieldnames or sorted(reader.fieldnames) != sorted(FIELDS):
        raise ValueError("expected columns: " + ",".join(FIELDS))
    seen = set()
    for row in reader:
        if None in row or any(not v or not v.strip() for v in row.values()):
            raise ValueError(f"line {reader.line_num}: extra or missing field")
        key = row["pair"].strip()
        if key in seen:
            raise ValueError(f"line {reader.line_num}: duplicate pair")
        seen.add(key)
        before, after = float(row["before"]), float(row["after"])
        if not all(math.isfinite(x) and x >= 0 for x in (before, after)):
            raise ValueError(f"line {reader.line_num}: invalid measurement")
        work = int(row["work_before"]), int(row["work_after"])
        errors = int(row["errors_before"]), int(row["errors_after"])
        if min(work) <= 0 or min(errors) < 0:
            raise ValueError(f"line {reader.line_num}: invalid counts")
        flags = [row[k].strip() for k in ("outputs_match", "guards_ok")]
        if any(flag not in ("0", "1") for flag in flags):
            raise ValueError(f"line {reader.line_num}: flags must be 0 or 1")
        if work[0] != work[1] or any(errors) or "0" in flags:
            raise ValueError(f"line {reader.line_num}: unequal work, errors, or failed checks")
        yield before, after, work[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("--direction", required=True, choices=("lower", "higher"))
    parser.add_argument("--min-gain", type=float, required=True,
                        help="minimum useful gain in the original metric unit")
    args = parser.parse_args()
    if not math.isfinite(args.min_gain) or args.min_gain < 0:
        parser.error("--min-gain must be finite and nonnegative")
    with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
        pairs = list(read_pairs(stream))
    if len(pairs) < 5:
        raise ValueError("need at least five distinct pairs")
    before, after, work = zip(*pairs)
    if len(set(work)) != 1:
        raise ValueError("split different workloads into separate files")
    sign = 1 if args.direction == "higher" else -1
    gains = [sign * (b - a) for a, b, _ in pairs]
    median = statistics.median
    gain = median(gains)
    spread = median(abs(x - gain) for x in gains)
    if not all(map(math.isfinite, (gain, spread, median(before), median(after)))):
        raise ValueError("numeric overflow")
    print(f"pairs={len(pairs)} work_per_run={work[0]}")
    for name, values in (("before", before), ("after", after)):
        print(f"{name}: median={median(values):g} range=[{min(values):g},{max(values):g}]")
    print(f"paired_gain={gain:g} paired_MAD={spread:g} threshold={args.min_gain:g}")
    # A descriptive screen, not a confidence interval or a release decision.
    wins = sum(x > args.min_gain for x in gains)
    if gain > max(spread, args.min_gain) and 5 * wins >= 4 * len(gains):
        print("CANDIDATE")
        return 0
    print("NO_CLEAR_GAIN")
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, csv.Error) as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        sys.exit(2)
