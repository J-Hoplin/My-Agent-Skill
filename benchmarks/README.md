# Harness regression checks

## Every change

From the repository root, run the same command as [GitHub Actions](../.github/workflows/harness.yml). Use Git 2.25+ and Python 3.9+ with UTF-8. No model, account, token or product checkout is needed. The tests use disposable local repositories.

```sh
python3 -B -m unittest discover -s tests -v
```

- [CLI tests](../tests/test_usage.py) exercise worktree isolation and cleanup guards, adapter creation, PRD destination precedence, checkpoint recovery, measurement and cache accounting. A streamed Claude reply spanning multiple files belongs entirely to its first usage interval.
- [Performance comparison tests](../tests/test_compare.py) cover latency, throughput, noisy samples and invalid wins from mismatched outputs, reduced work, failed checks or duplicate pairs.
- [Catalog checks](../tests/test_harness.py) require all 13 skills, matching directory and frontmatter names, README links and local Markdown file targets. These checks cannot infer whether an agent follows the prose.
- [Recovery benchmark](../tests/test_checkpoint.py) creates a coordinator and a linked worker checkout, saves real checkpoints and resumes from the worker. It checks task values, branch, SHA, decisions, handoff, blocked work, a dependency chain, retained review evidence, explicit inclusion and preservation of omitted records.

## Performance budgets

Run only the recovery benchmark with `python3 -B -m unittest discover -s tests -p test_checkpoint.py -k benchmark`. Run the loading checks with `python3 -B -m unittest discover -s tests -p test_harness.py`.

| UTF-8 payload | Initial bytes | Maximum bytes |
| --- | ---: | ---: |
| Resume 6 tasks | 828 | 920 |
| Resume 24 tasks | 1,223 | 1,350 |
| Resume 48 tasks | 1,751 | 1,930 |
| 24 active parallel tasks | 1,814 | 2,000 |
| 24 tasks with transitive dependencies | 2,595 | 2,860 |
| Four repositories, seven roles | 978 | 1,080 |
| Paused run, duplicate title and dirty worktree | 450 | 500 |
| Workflow and orchestration entry files | 16,427 | 18,000 |
| All SKILL.md files combined | 89,143 | 97,000 |

The first three workloads keep six relevant tasks fixed and increase unrelated completed history. The others stress active work, dependency retention, cross-clone isolation and recovery separately. Each measures one compact JSON response including its newline. The cap allows about 10% growth. Entry sizes measure prompt material on disk. Byte counts are stable proxies for payload growth. They do not predict model tokens, latency or cost. Use [provider usage measurements](../autonomous-context/references/usage.md) on matched runs for those token comparisons.

The [limits](budgets.json) are checked in. CI never regenerates them. If requirements change, document the old and new measurements, the specific new information retained and the reason for changing a limit. Review fixture, scoring and workflow changes separately from the implementation. The CI notice is advisory. Requiring a passing check for merge depends on repository rules.

## Before releasing changes to agent behavior

[decisions.py](decisions.py) builds a synthetic decision exercise from the checked-out skill instructions. Use a fresh, tool-disabled session with an approved provider for each revision. Inspect the prompt before sharing it. Never submit private source, logs or credentials. No model runs automatically in CI.

```sh
work=$(mktemp -d)
python3 -B benchmarks/decisions.py > "$work/prompt.txt"
# Supply only prompt.txt to the model. Save its raw JSON answer as answer.json.
python3 -B benchmarks/decisions.py --grade "$work/answer.json"
```

[scenarios.json](scenarios.json) groups 30 cases into six suites. Use `--suite recovery` on **both** commands to generate and grade just that group. Omit the option for the full suite. Each record has a stable ID and contains a question, choices and a zero-based answer index. Add cases to the relevant group when behavior changes. Never pass the scenario file itself to the model.

| Suite | Cases |
| --- | --- |
| routing | Discovery, performance, incident, usability, unclear requirements |
| approval | Draft approval, small changes, destination changes, local-only work, disproven hypotheses |
| placement | Orca child roles, reuse, dirty targets, unavailable UI, new host |
| execution | Parallel work, overlap, multiple repositories, blocked dependencies, peer relay |
| recovery | Lost authority, uncertain activity, exhausted fallback, compaction, cancellation |
| delivery | PR-only stop, independent review, external feedback, changed head, cleanup |

The grader rejects missing or extra cases, wrong actions and non-integer choices. Keep the expected choices outside the model context. Require all decisions correct in the evaluated sample. Investigate each failure before release. Record commit, model, effort, repeats, failing IDs and input/output usage. Compare revisions using identical cases and settings. Repeat before drawing conclusions from a single model response.

This exercises decisions about routing, approval, task isolation, recovery, publication limits and independent review. It does not execute tools, change live permissions, verify the Orca sidebar or prove a real agent completed a workflow. Test those separately in an authorized sandbox.
