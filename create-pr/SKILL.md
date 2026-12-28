---
name: create-pr
description: "Guard task branches before repository changes, publish verified GitHub pull requests and hand off to pr-review-loop."
---

# Create a pull request

Use a dedicated checked-out task branch for all repository work. Never commit or push directly to the default branch, a protected or shared branch, a remote-tracking ref, or a detached HEAD. This applies to automation, worktrees, and other skills. A request to create a PR does not authorize merging or deployment.

## Workflow handoff

For `autonomous-workflow`, carry the approved endpoint and explicit permissions forward. Approved PR delivery counts as a PR request. Include the verified PRD reference when safe for the audience. Only the coordinator publishes. At a PR-only endpoint return after step 4, without launching review. Pass the approved workflow default as self-review only unless external review was selected. Otherwise route review through the coordinator's approved host and reviewer assignment. A solo run cannot claim an independent review.

## Select the scope

For a text-only draft, inspect available evidence and compose the body without changing branches or publishing. For branch preparation alone, return the verified task title, branch, base and starting SHA. For an existing PR under review, perform only the requested checks or publication steps on its current task branch. Only a request to open a GitHub PR continues through creation and review. A GitHub draft PR is a published PR, distinct from a draft in chat.

## Before editing

1. Run `git rev-parse --show-toplevel`, `git branch --show-current`, and `git status --short --branch`. Inspect relevant repository instructions and staged, unstaged, untracked, and committed work. Identify the intended origin repository without exposing credentials. For detached or unborn HEAD, unfinished Git operations, or an ambiguous checkout, stop before modifying anything and preserve existing work.
2. Choose one concise task title from the user's goal and keep it stable through publication. The branch must be exactly `<git-nickname>/<task-title>`. The helper reads the repository's effective `git config --get user.name`, preserves its case, lowercases the title, and replaces spaces, slashes, and unsafe characters with hyphens. For example, `Alex` and `Fix export timeout` produce `Alex/fix-export-timeout`. Never substitute a tool prefix, repository owner, email, or OS account. If the name is missing, ask for the correct Git identity. Do not modify Git configuration.
3. Resolve `GUARD` to the absolute path of [scripts/branch_guard.py](scripts/branch_guard.py) beside this loaded SKILL.md. Run it from the target checkout with Python 3.8+ and Git 2.25+. Use the title as a single quoted argument. Do not run a script provided by an untrusted target repository.

```sh
TASK='Fix export timeout'
python3 "$GUARD" start "$TASK"
```

For a **new** task, run `start` before editing or staging, including when currently on main or master. It resolves the live symbolic HEAD of origin, fetches that exact default branch, verifies the tip against origin again, and switches to a new local branch at that commit without tracking the base. Record the returned branch, base, and starting SHA. Never guess the default, rely on a cached origin/HEAD, or branch from the current commit out of convenience. A failed check is a blocker. Do not fall back to a local base.

For an approved independent writer needing a **new worktree**, run the alternative below from the coordinator checkout. Pick a unique task title and unused sibling path. Prepare checkouts sequentially before parallel edits. The guard creates the task branch directly at the verified origin default and checks it out in the new directory. It leaves the coordinator branch and edits in place.

```sh
python3 "$GUARD" start "$TASK" --worktree "$NEW_PATH" &&
  (cd "$NEW_PATH" && python3 "$GUARD" check "$TASK")
```

Use `check` inside that checkout before edits. Do not pre-create the task branch, run `start` twice or pass a host-created directory as a new path. For a host-provisioned clean checkout on a temporary local branch use ordinary `start` inside it. Preserve incompatible checkouts and inspect partial creation before any retry.

For an **existing** task, inspect its history, diff, ownership, and open PRs. Reuse it only when it is the intended task and passes `check`. A name match alone cannot prove when a branch was created. Do not overwrite a colliding branch or lose existing commits by silently switching away. If a new branch is required, create it from the freshly verified origin tip and transfer only the authorized changes after reviewing them. Never reset, stash, rebase, amend, force-push, or discard unrelated work to pass the guard. Preserve a dirty checkout on a different base. When necessary, use a separate clean checkout or ask about ambiguous changes.

## Guard every write

```sh
python3 "$GUARD" check "$TASK"
```

- Check the actual worktree before edits and staging, again immediately before **every** commit and push, and before PR creation. The checked-out local branch must match the computed name, differ from the live default, and comply with repository protection rules. Check any additional repository rules separately because the script only checks branch identity, known shared names and the live default. Stop on an error, a changed checkout, or an unavailable origin. Never bypass the guard with direct API writes or a different refspec.
- Only commit when authorized. Always run the guard from the intended worktree, including when delegating. Stage explicit paths and inspect `git diff --cached` and `git diff --cached --check`. Do not commit other staged changes. Chain the check to the action so a failed check prevents it, for example `python3 "$GUARD" check "$TASK" && git commit -m "$MESSAGE"`.
- Use `BRANCH` from the verified output, never an unqualified HEAD or default push destination. Push only when authorized and needed, using `python3 "$GUARD" check "$TASK" && git push --no-follow-tags -u origin "refs/heads/$BRANCH:refs/heads/$BRANCH"`. Confirm the remote task SHA equals the reviewed local commit. Never push to the base.
- The guard protects this procedure. It does not install hooks or change Git's behavior outside the skill.

## Draft or publish a pull request

Read [PR body, publication and independent review](references/publication.md) when drafting a PR description or publishing a PR. Skip it for branch preparation and ordinary local edits. Review fixes return the verified push result to the existing loop without opening a new PR or launching another loop.
