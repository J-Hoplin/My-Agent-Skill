# Native sessions

Check the client exposes real child agents and visible activity in this session. Use the client's current tool schemas, respecting local concurrency and delegation limits. If only a shell, role prompt or hidden job is available, report the limitation and return to the coordinator for a decision.

Before replacing a lost or finished worker, follow [recovery](recovery.md). Check native status, messages and checkout changes. Resume the existing worker for the same task when possible.

For parallel edits, use `create-pr` from the coordinator to run `start "$TASK" --worktree "$NEW_PATH"` per independent task. Pass the verified absolute checkout path to the worker and require `check` there before edits. Do not request another isolation layer. If the host provisions its own clean checkout, use ordinary `start` from its temporary local branch. On detached HEAD or a collision, follow recovery. Never let a worker switch the coordinator's branch.

## Codex

Use the native subagent capability (for example `spawn_agent`) from the parent thread. Supply a descriptive task name and bounded instructions. Record the returned child path or ID. Inspect status with the available agent list, wait for results and use messaging or follow-up for revisions. Shared filesystem access is common. Specify the approved working directory and verify it before edits.

## Claude Code

Use the native Agent tool with a clear task description, prompt and available agent type. Use foreground execution for dependencies and background tasks for independent work when supported. Track the returned agent/task identifiers and collect completion reports in the parent session. Verify the checkout and base for worktree isolation before writing. Use the host's supported resume mechanism for corrections.

For both hosts, verify that the worker can address the intended sibling in the approved team. Parent-to-child messaging alone does not establish this. If unsupported, return the dependency question with its target task ID to the parent for relay. Check native activity or status in the parent. Report the actual representation and any unavailable UI checks. Neither host requires an Orca installation.
