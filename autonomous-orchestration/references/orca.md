# Orca workspace placement

Every approved assignee needs a **distinct direct child workspace** in the coordinator's left sidebar under **하위 N개**. This includes Inventory, implementation, read-only verification, QA and independent review. Label each child with its task ID and role. A chat, agent count, Run, Task dependency or `worker-start --parent` (Task ID) cannot prove workspace placement. Never use `--worktree current`, a top-level workspace or a hidden provider subagent to satisfy this requirement.

Load Orca's installed `orchestration` skill and session-matched guide. Use its selected executable in place of ORCA below. Verify flags with local help. Examples assume local Git work. For folder parents, other repositories or remote placement, load the guide's placement reference first. Do not assume cross-host nesting works.

## Before dispatch or resume

1. From the coordinator session, verify the actual caller workspace and environment against the intended parent using `worktree current --environment local --json` and `worktree show --environment local --worktree <parent-selector> --json`. Pin the stable identity, repository and absolute path. Do not infer the parent from the focused tab, a role name or a worker's current directory. Record the initial direct children and visible sidebar count.
2. For each approved role, reconcile its Run, Task, Dispatch and terminal with the actual workspace and session. Use scoped `orchestration task-list`, `worker-list`, `dispatch-show` and `worktree list --repo <repo-selector>` plus `worktree show` for exact matches. Check coverage, pagination, retained sessions and uncertain receipts. Missing visibility is not proof of absence.
3. Keep the **placement workspace** separate from the **work target**. Record the authorized target and access mode below before starting a worker. Include the roles, workspace creation or relinking, and any required access in the approved plan.

## Reuse first

- For an existing dedicated workspace, compare its actual direct parent identity and environment to the pinned coordinator, even on resume. Keep a correct link. For a missing or wrong link, confirm ownership, authorization and absence of cycles or unrelated use. If authorized, repair only that metadata and immediately read it back. Do not move the coordinator, shared workspaces or unrelated sessions.

```text
ORCA worktree set --environment local --worktree <child-selector> --parent-worktree <parent-selector> --json
ORCA worktree show --environment local --worktree <child-selector> --json
```

- Keep the same eligible session. For an owned dispatch, follow the guide's `orchestration send --to dispatch:<id>` protocol for follow-ups and inspect its receipt, including reopen versus fresh start. Never restart a live worker to fix placement. Use an existing workspace selector with `worker-start` only when no matching session exists and dispatch is approved. Selecting a workspace alone neither sets its parent nor reuses a chat. Omit creation flags for existing workspaces.
- A worker sharing the coordinator's workspace cannot be nested by reparenting that workspace. If no supported session-preserving move exists, report the limitation and request a migration decision. Do not duplicate, stop, release or replace it to change the count. Keep the initial reviewer independent from implementation. Reuse that reviewer for rechecks.

## Create only missing roles

After approval, launch from the verified coordinator itself. Use its Run and a unique role-specific name. For example, for a new read-only Git child:

```text
ORCA orchestration worker-start --environment local --task <task-id> --worktree new-child --name <task-role> --display-name "<task-id> · <role>" --setup skip --agent <approved-agent> --json
```

Use the approved Task already bound to the coordinator’s Run or the guide's spec form. Include target instructions in the assignment before it starts. Follow explicit model choices and setup permissions. A child may start at the repository default rather than the caller's commit. A supported `--base-branch` can select a verified ref for a new workspace but cannot carry uncommitted changes. Never create a second Git worktree inside an Orca child.

## Preserve the work target

- **Read-only roles:** Give the worker the real absolute source path, repository, verified base and head SHAs, PR revision when applicable, and whether to review committed changes, local changes or both. Enforce read-only access with host controls where available. `--setup skip` suppresses setup only. Never grant write access for placement. The worker must not edit, switch, stage, commit, apply patches, run setup or run checks with write side effects. Do not run branch guard `start` for these roles.
- Verify the actual source using `git -C "<target>" rev-parse --show-toplevel HEAD`. For published review compare the exact base and head using the approved PR diff. Keep unrelated working changes separate. For local verification inspect staged and unstaged diffs separately, status and relevant untracked files. Preserve additions, deletions and binary changes. Never substitute the child checkout's clean HEAD for dirty source. If direct reads are unavailable, use an approved read-only snapshot containing the exact revisions and in-scope diff evidence, including untracked content where needed. Exclude secrets. Recheck revision and diff content after review. On drift, missing evidence or unavailable read-only access, mark the affected checks incomplete.
- **Writers:** Use ordinary `create-pr` guard `start` in a clean, newly provisioned child on a temporary local branch, then `check` before edits. For existing work verify the intended checkout with `check`. Keep dependent writes sequential on the approved guarded integration target from distinct role workspaces. If that target cannot be accessed safely, block the affected task. Never silently edit a stale child copy.

## Verify both layers

1. After each creation, reuse, repair or recovery, verify the receipt and session mapping. Re-read workspace metadata and compare the exact child, direct parent and environment. A top-level fallback warning, wrong parent, duplicate ID or missing proof is not success. Inspect existing state before any retry.
2. In Orca's GUI expand the intended coordinator's **left sidebar → 하위 N개**. Match each expected role label and workspace to a distinct direct row. Reconcile the total with pre-existing children, reused rows and new links. Check again before reporting. For example, if Inventory was the only child and verification and QA are separate approved roles, expect three direct rows. Three chat entries with only Inventory in the sidebar fail this check.
3. Report each role, child and parent IDs, Dispatch, actual target path/SHA and diff scope, read-only status, metadata result and GUI result separately. If GUI access is unavailable report **GUI unverified** even with correct metadata. If nesting, safe reuse or target access is unsupported, name the limitation and affected roles. Never claim full placement or create extra sessions as a workaround.

Follow Orca's receipt, wait and wakeup protocol. Use peer messaging only when supported. Otherwise workers use `ask` with the target task ID and end their turn. The coordinator uses `send` and `reply`. Reserve `worker_done` for final results.
