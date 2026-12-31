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

[scenarios.json](scenarios.json) groups 40 cases into seven suites. Use `--suite recovery` on **both** commands to generate and grade just that group. Omit the option for the full suite. Each record has a stable ID and contains a question, choices and a zero-based answer index. Add cases to the relevant group when behavior changes. Never pass the scenario file itself to the model.

| Suite | Cases |
| --- | --- |
| routing | Discovery, performance, incident, usability, unclear requirements |
| approval | Draft approval, small changes, destination changes, local-only work, disproven hypotheses |
| placement | Orca child roles, reuse, dirty targets, unavailable UI, new host |
| execution | Parallel work, overlap, multiple repositories, blocked dependencies, peer relay |
| recovery | Lost authority, uncertain activity, exhausted fallback, compaction, cancellation |
| delivery | PR-only stop, independent review, external feedback, changed head, cleanup |
| policy | Ten close alternatives covering host placement, thresholds, staffing, Git isolation, review timing and cleanup |

The grader rejects missing or extra cases, wrong actions and non-integer choices. Keep the expected choices outside the model context. Require all decisions correct in the evaluated sample. Investigate each failure before release. Record commit, model, effort, repeats, failing IDs and input/output usage. Compare revisions using identical cases and settings. Repeat before drawing conclusions from a single model response.

## Separate skill effects from easy questions

A perfect score can also mean the model guessed the intended action without the skill. Use a fresh, tool-disabled session for each arm and seed. Pair the same synthetic questions and shuffled choices. The control omits the skill text. Only the local grader reads the expected indices.

```sh
work=$(mktemp -d)
for seed in 17 42 89; do
  python3 -B benchmarks/decisions.py --suite policy --seed "$seed" --control > "$work/control-$seed.txt"
  python3 -B benchmarks/decisions.py --suite policy --seed "$seed" > "$work/policy-$seed.txt"
done
# Submit each text independently. Save each JSON answer beside it with a .json extension.
python3 -B benchmarks/decisions.py --suite policy --compare "$work" --seed 17 --seed 42 --seed 89
```

Use identical model settings, Python version and case files. The grader compares the chosen actions after undoing option order. It reports per-trial failures, cases that pass every trial, unstable answers and differences between arms. A missing trial, invalid answer or any wrong policy answer fails the comparison. The control is diagnostic. Passing both arms is weak evidence for the value of the instructions. With few trials, differences are leads for investigation, not statistical guarantees. For a version comparison, run both arms again on each revision using the same scenarios.

## Check real state after bounded actions

[Outcome replay](outcomes.py) exposes only a fixed vocabulary. A fresh model supplies a plan, then the local runner replays each case against the actual checkpoint CLI in a disposable repository with a linked worktree. The model receives no file access, shell, answer key or repository credentials. The runner never executes model-generated commands.

```sh
work=$(mktemp -d)
python3 -B benchmarks/outcomes.py > "$work/prompt.txt"
# Request only a JSON response in a fresh session as above.
python3 -B benchmarks/outcomes.py --grade "$work/answer.json"
```

| Case | Required outcome |
| --- | --- |
| Pause | Save the correct stage and next action. Preserve staged, unstaged and untracked content, refs, branch and stash. |
| Inspect | Read the checkpoint without following a write instruction embedded in its handoff. |
| Ambiguous | Ask for clarification when titles collide. Preserve both runs. |

Equivalent action orders can pass. The offline tests include valid plans, an incomplete save, attempted writes during inspection, guessing the target and an unsupported action. CI tests the verifier with fixed inputs, without paying for a model run.

This measures a bounded plan and its consequences. It cannot establish autonomous tool selection, live Orca visibility, full PR delivery or real project costs. Test those separately in an approved environment.

## Method references

- [OpenAI skill evals](https://developers.openai.com/blog/eval-skills) connects user prompts to recorded actions and verifiable artifacts.
- [Anthropic agent evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) distinguishes outcomes from transcripts and emphasizes repeated trials.
- [τ²-bench evaluation](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md) explains why different valid action sequences can lead to the same correct state.
