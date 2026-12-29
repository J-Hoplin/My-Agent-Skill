# Resume without repeating effects

Use after interruption, failure, ambiguous dispatch or stalled dependencies. Resume via the active host. Never claim a background job or a surviving worker without evidence.

1. Recover the approved plan, permissions, task IDs, PRD destination, checked-out paths and verified revisions from the conversation and host receipts. Verify repository identity, current branch, status, staged and unstaged diffs, untracked outputs and the remote head. Preserve unrelated work. Reconcile existing issues, commits, pushes and PRs before repeating any write. Do not infer approval from artifacts.
2. Match each task to its last dispatch and actual checkout. Check host status and messages before assuming a timeout means failure. Use Orca Run, Task and Dispatch IDs or native agent and task IDs. In Orca recheck [direct parent and sidebar placement](orca.md) before reusing a session. A missing row alone never justifies replacement. If visibility is lost, verify inactivity before replacing a writer. Keep uncertain workspaces untouched.
3. For a live worker, relay the missing input or wait for its result. For a completed worker, verify the patch against its assigned base and integrated state. Retest stale evidence. For a failed worker, diagnose the cause, preserve useful changes and resume the same assignment through the supported follow-up mechanism. Retry only after a material change. If resumption is impossible, apply the approved replacement rule below.
4. For cycles or unresponsive peers, establish the minimum shared contract and order the work within scope. Recheck affected assumptions. If a host creates a detached or incompatible worktree, preserve it. Use a previously approved clean, guarded checkout sequentially if available. In Orca retain the distinct role workspace and block if that placement cannot be preserved. Never use an unguarded branch or overwrite partial work.
5. Continue unaffected authorized tasks. Bundle missing approvals and unresolved decisions in one request. On cancellation stop dispatch, use the approved host cancellation mechanism where available and report outstanding workers. On resume re-enter the coordination loop at the first unfinished task.

For PR feedback, keep the same PR and guarded branch. Give the original owner the current verified revision and a focused reproduction. Do not reuse a stale patch. Recheck the revised head with an approved independent reviewer. If the approved reviewer cannot resume, follow the replacement rule above.

## Replacement within approval

If the human approved the proposed fallback, use it without another prompt only after confirming the original worker is inactive and cannot resume. Replace one-for-one, at most once per assignment, including a reviewer recheck. Keep the same host, approved agent constraints, task, checkout, access, write boundaries and concurrency. Preserve reviewer independence. Check the original diff before handoff, pass only the remaining work and verified revision, and record the old and new IDs in the brief. Never restart an unchanged failing operation.

If approval is missing, the old worker might still be active, identity was mandatory, or the limit was reached, do not dispatch. Resolve uncertainty first and ask for any necessary change. Continue unrelated tasks.
