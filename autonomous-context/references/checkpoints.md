# Local checkpoints

Use Python 3.8+ and the installed [checkpoint.py](../scripts/checkpoint.py) from the intended Git checkout. Set `CP` to its absolute path. The helper resolves `git rev-parse --git-common-dir` and uses only `my-agent-skills/runs/<run-id>/` beneath the standard shared `.git` directory. Linked worktrees share records. Other clones do not. Unsupported layouts, denied writes or missing Python fall back to an in-chat summary. Never redirect storage to the product tree.

## Coordinator

Use `list` before resuming. For a new approved run, supply a short, sanitized title and brief. Capture the generated ID and revision. Examples use illustrative data.

```sh
python3 "$CP" list
printf '%s\n' 'Preserve current search filters. Verify exported IDs.' | python3 "$CP" init 'Filtered export'
```

Set `RUN` to the returned ID. Use the latest revision for each save. State patches retain omitted tasks and replace each supplied task record in full. The coordinator runs saves from the integration checkout so the recorded branch and HEAD refer to that checkout.

```sh
printf '%s\n' '{"stage":"implementing","prd":"issue #42","tasks":{"search":{"owner":"worker-1","status":"running"},"export":{"depends":["search"],"status":"pending"}}}' | python3 "$CP" save "$RUN" 1
printf '%s\n' 'Keep empty filters equivalent to selecting all.' | python3 "$CP" note "$RUN" decisions
printf '%s\n' 'Check the search patch before starting export.' | python3 "$CP" note "$RUN" handoff
python3 "$CP" show "$RUN"
python3 "$CP" show "$RUN" handoff
```

- `state.json` holds stage, title, ID, revision, time, branch, head, optional `prd`, `pr`, `next` and task records. Stages are `planned`, `implementing`, `verifying`, `review`, `paused` and `complete`.
- Use short lowercase task IDs with digits, underscores or hyphens. Include `status` (pending, running, blocked, done or cancelled) and relevant `owner`, `depends` (task ID array), `branch`, `base` and `result`. Record worker IDs and verified integrated revision in the result or handoff. Resolve cycles before dispatch.
- `brief.md`, `decisions.md` and `handoff.md` are compact snapshots. Each note replaces the previous content, so retain applicable decisions. Write notes before advancing state. Only state saves advance the revision. Each file is replaced atomically. After an interruption reconcile files with actual work. A busy lock or rejected revision requires inspection before retry.
- Finish by saving stage `complete` after all tasks are done or cancelled. Use `list --all` to find closed runs. Never mark an unresolved blocker complete.

## Compact recovery

```sh
python3 "$CP" resume "$RUN"
python3 "$CP" resume "$RUN" --include review --include api
```

Use actual task IDs. The read-only view returns the brief, decisions and handoff if present, unfinished tasks, their transitive dependencies and any explicitly included records. Set `"retain":true` on a task when its result matters beyond completion, especially independent review SHAs, shared contracts, unresolved risks and integration evidence. Other terminal tasks appear as ID and status only. An omitted result supplies no proof. Use `--include` for relevant IDs or `show` for full state and specific notes. Reconcile the open and omitted IDs with the roster. Confirm indirect dependencies, prior review decisions and revision changes against live evidence before acting.

No-op saves with unchanged HEAD preserve the current revision. Always use the revision returned by the last successful save. Rewriting an identical note leaves the file untouched.

## Task notes

Only use the assigned ID. Send the coordinator a short result even if saving fails. Shared ownership is an instruction to agents, not OS-level isolation.

```sh
printf '%s\n' 'Changed search filters. Unit tests passed. Export integration pending.' | python3 "$CP" note "$RUN" task:search
python3 "$CP" show "$RUN" task:search
```

This replaces `tasks/search.md`. Include only a summary, references to changed paths, checks and blockers. Notes and state patches are limited to 8,192 characters each. Keep initial briefs within 4,096 characters and total state within 65,536 characters.
