# Finish only resources created by this run

1. At allocation retain the host receipt, task ID, creator, worker ID, workspace ID, checkout path, local branch and full starting SHA. Distinguish existing resources from newly created ones. Missing evidence means keep.
2. After the agreed endpoint, verify integration, tests, review and any remaining dependencies. Keep workers needed for rechecks. For each finished assignment, prefer the same worker for related follow-ups. Release an idle worker only when the approved plan includes that specific release and the host confirms eligibility. Use the host's supported lifecycle operation, then verify status. Never kill a live process or close a user-owned session.
3. For a disposable local Git worktree provisioned by the coordinator, run the [read-only check](../scripts/check_cleanup.py) from the integration checkout. Pass the exact path, branch and original SHA from the creation receipt. Check each resource separately.

```sh
python3 "$ORCHESTRATION/scripts/check_cleanup.py" "$WORKTREE" "$BRANCH" "$START_SHA"
```

4. A pass only establishes Git preconditions. Confirm ownership, inactivity, approval for removal, integrated results and absence of unique work again immediately before action. Keep dirty worktrees even when their patches were copied. Never reset, stash or discard files to make a check pass. Keep Orca-managed children and other host-owned workspaces under host lifecycle rules. Never remove them with Git. Preserve review targets, shared branches and the integration checkout.
5. Only for eligible, explicitly approved local resources, remove the exact worktree with `git worktree remove "$WORKTREE"`. Verify the path and registration are gone. If local branch deletion was also approved, recheck its SHA and ancestry and use `git branch -d -- "$BRANCH"`. Stop on refusal. Never use force, wildcard cleanup, remote deletion or global pruning. Report released, retained and blocked resources with reasons. Keep run records unless separately asked to delete them.

Without prior cleanup approval, give a single list of eligible candidates. Skip cleanup entirely for read-only work, cancellation or incomplete recovery.
