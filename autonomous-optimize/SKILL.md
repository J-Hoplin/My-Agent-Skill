---
name: autonomous-optimize
description: "Find and improve performance and resource bottlenecks across a system. Use for latency, throughput, CPU, memory, database load, cost reduction, or iterative benchmarking. Measures the baseline, changes one cause at a time, and compares again. Keep diagnostic requests read-only. Skip for product discovery and unrelated cleanup."
---

# Find the bottleneck and verify the improvement

When the goal is broad, choose a user-visible wait or a resource cost for equivalent work. Identify the bottleneck independently. Report the outcome concisely and preserve the evidence behind each decision.

## 1. Choose where to intervene

- Check project instructions, requested scope, permitted environments, and budget. For diagnosis alone, investigate read-only and propose an experiment. For an improvement request, implement and verify within the authorized local scope. Production load tests, operational changes, commits, pushes, publication, and deployment require corresponding authorization.
- Connect existing telemetry, profiles, user journeys, and code. When observability tools are unavailable, find a reproducible scenario starting at a real entry point. Trace the critical path across rendering, network, server, storage, and background work. Keep profiling overhead out of comparison runs.
- For latency, weigh time lost and affected users. For resource use, consider cost per operation and frequency. Distinguish process utilization from CPU time per request. Check active work for overlap. Pick the most consequential testable candidate and explain why the runner-up can wait.

## 2. Fix the comparison before changing code

| Decision | What to pin down |
|---|---|
| Goal | One primary metric per experiment, unit, direction, start and end events, smallest useful change |
| Workload | Same input, permissions, concurrency, repetitions, toolchain, build mode, and warmup. Separate cache hits and misses |
| Correctness | Completed operations, equivalent outputs, authorization boundaries, errors, retries, and timeouts |
| Side effects | CPU, memory, queries, and costs in other components, time to interaction, full completion time |
| Stop conditions | User targets, budget, regression limits, and when the remaining hypotheses no longer justify another run |

Prefer the user's targets and existing service objectives. Otherwise set a provisional criterion grounded in repeated baseline variation and practical impact. Label assumptions and record existing failures. Check the measurement path and workload when the symptom cannot be reproduced. Avoid stacking speculative changes without a working comparison.

For example, an earlier first card is useful only if its values remain correct and filters become usable within the agreed limit. When aggregate CPU falls, check whether authentication now exceeds capacity on a single service.

## 3. Test one hypothesis at a time

1. Preserve the baseline. Predict which observation should move and why. Consider removing unnecessary work, deduplicating it, doing less, deferring it, bounding concurrency, or reducing unit cost.
2. Change the narrowest point that owns the cause. Interleave baseline A and candidate B under identical conditions. Mix AB and BA order to reduce drift. Record each run's measurements, errors, work completed, and output comparison. Compute tail latency from enough requests within each run.
3. Run the affected regression checks. Keep a change only when outputs and safeguards pass and the gain exceeds ordinary variation. When it fails or remains inconclusive, isolate and undo only the current experiment's edits. Preserve concurrent and pre-existing work.
4. Use accepted changes as the next baseline. Record rejected hypotheses to avoid repeating them. Stop when the target is met, the budget is spent, no worthwhile hypothesis remains, or reproduction is blocked. Compare the final state directly against the original baseline. Never sum improvement percentages across experiments.

If installed, consult pstack's `benchmark-checklist` and the Hillclimb playbook in `poteto-mode` for measurement principles. Use only available tools and explicitly granted permissions.

## Optional comparison tool

Prefer an existing benchmark's decision procedure. Otherwise use [scripts/compare.py](scripts/compare.py) with Python 3.8 or newer. Resolve the script relative to this skill directory. The example compares latency in milliseconds.

```csv
pair,before,after,work_before,work_after,errors_before,errors_after,outputs_match,guards_ok
1,102,86,1000,1000,0,0,1,1
2,100,84,1000,1000,0,0,1,1
3,103,85,1000,1000,0,0,1,1
4,101,86,1000,1000,0,0,1,1
5,100,87,1000,1000,0,0,1,1
```

```sh
python3 scripts/compare.py runs.csv --direction lower --min-gain 5
```

Use one file per metric and workload, with at least five independent pairs. Set `work_*` to completed user operations. For throughput, time a fixed amount of work, express the result in operations per second, and use `higher`. Set each flag to 1 only after verifying output equivalence or the agreed safeguards respectively. Use 0 for an unknown check.

- Exit 0, `CANDIDATE`. Median paired gain exceeds both the median absolute deviation (MAD) of paired gains and the minimum useful change. At least 80% of pairs exceed that minimum. This descriptive screen cannot establish statistical significance or authorize acceptance.
- Exit 1, `NO_CLEAR_GAIN`. The metric regressed or the evidence is weak. Inspect direction and variability in the raw measurements.
- Exit 2, `INVALID`. Errors, unequal work, failed checks, insufficient pairs, or malformed input. This tool is for error-free, fixed-workload comparisons. Never drop failed samples to obtain a pass.

## Report

Lead with keep, reject, or inconclusive in the user's language. Include before and after values with units, sample count and range, side effects, regression results, and a reproducible command or evidence location. Distinguish simulated local results from production observations. Identify the next useful experiment if a bottleneck remains. For recurring mistakes, consider a structural fix or an automatic check.
