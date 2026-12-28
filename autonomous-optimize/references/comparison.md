## Optional comparison tool

Prefer an existing benchmark's decision procedure. Otherwise use [scripts/compare.py](../scripts/compare.py) with Python 3.8 or newer. Set `SKILL_DIR` to the absolute directory containing the parent SKILL.md and `RUNS_CSV` to the absolute measurement file path. Verify both paths first. Keep the project working directory. The example compares latency in milliseconds.

```csv
pair,before,after,work_before,work_after,errors_before,errors_after,outputs_match,guards_ok
1,102,86,1000,1000,0,0,1,1
2,100,84,1000,1000,0,0,1,1
3,103,85,1000,1000,0,0,1,1
4,101,86,1000,1000,0,0,1,1
5,100,87,1000,1000,0,0,1,1
```

```sh
python3 "$SKILL_DIR/scripts/compare.py" "$RUNS_CSV" --direction lower --min-gain 5
```

Use one file per metric and workload, with at least five independent pairs. Set `work_*` to completed user operations. For throughput, time a fixed amount of work, express the result in operations per second, and use `higher`. Set each flag to 1 only after verifying output equivalence or the agreed safeguards respectively. Use 0 for an unknown check.

- Exit 0, `CANDIDATE`. Median paired gain exceeds both the median absolute deviation (MAD) of paired gains and the minimum useful change. At least 80% of pairs exceed that minimum. This descriptive screen cannot establish statistical significance or authorize acceptance.
- Exit 1, `NO_CLEAR_GAIN`. The metric regressed or the evidence is weak. Inspect direction and variability in the raw measurements.
- Exit 2, `INVALID`. Errors, unequal work, failed checks, insufficient pairs, or malformed input. This tool is for error-free, fixed-workload comparisons. Never drop failed samples to obtain a pass.
