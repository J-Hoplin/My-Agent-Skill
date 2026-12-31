# Measure one workflow

Use [usage.py](../scripts/usage.py) only with authorized, explicitly identified Codex rollout or Claude Code conversation JSONL files. No global scan. For Orca map the Run, Task and Dispatch receipts to underlying provider sessions, including child agents. Count each provider event once. Never add Orca dashboard totals to the same logs.

Use a half-open interval from workflow invocation to the endpoint with timezone offsets. Separate unrelated work and reused sessions into disjoint intervals. Pass a flag for each contributing file. Use complete chronological Codex logs so the preceding cumulative counter is available. Claude usage comes from assistant messages. Single-command JSON summaries and compressed logs are outside this reader's scope.

```sh
python3 "$CONTEXT/scripts/usage.py" --since "$START" --until "$END" \
  --codex "$ROLLOUT" --claude "$TRANSCRIPT"
```

- The helper reads provider records locally and prints counts only. Codex contributes cumulative deltas (first event uses last usage to exclude inherited totals). Claude contributes the largest cumulative usage per message ID, including cache creation, to the interval containing its first nonzero usage event. Supply the same complete files for adjacent intervals, including late updates. A valid Claude log with no message starting in the interval returns zero calls. Input includes cache reads. Report both total and total minus cache reads, including output in each. Neither is cost or context occupancy.
- Record harness revision, host, model, effort, execution mode, task mix, completed outcomes, retries, verification and rework beside the totals. Compare matching completed outcomes using (baseline − candidate) / baseline. Include checkpoint preparation, retries, resumed work and verification. Separate incomplete runs and missing providers. Do not claim savings for a partial sample or zero baseline.
- A malformed stream, unsupported format or a file with no usage records is a measurement gap. The reader cannot prove task attribution. Verify the window, session ownership and duplicate coverage. Do not copy raw events or session paths into public output.
