---
name: create-pr
description: "Start repository changes on a checked-out Git nickname/task-title branch from the latest origin default, verify branch safety before commits and pushes, and prepare, open, or update a GitHub pull request. Use before editing when a PR is requested, and for branch preparation delegated by autonomous-workflow."
---

# Create a pull request

Use a dedicated checked-out task branch for all repository work. Never commit or push directly to the default branch, a protected or shared branch, a remote-tracking ref, or a detached HEAD. This applies to automation, worktrees, and other skills. A request to create a PR does not authorize merging or deployment.

## Before editing

1. Run `git rev-parse --show-toplevel`, `git branch --show-current`, and `git status --short --branch`. Inspect relevant repository instructions and staged, unstaged, untracked, and committed work. Identify the intended origin repository without exposing credentials. For detached or unborn HEAD, unfinished Git operations, or an ambiguous checkout, stop before modifying anything and preserve existing work.
2. Choose one concise task title from the user's goal and keep it stable through publication. The branch must be exactly `<git-nickname>/<task-title>`. The helper reads the repository's effective `git config --get user.name`, preserves its case, lowercases the title, and replaces spaces, slashes, and unsafe characters with hyphens. For example, `Alex` and `Fix export timeout` produce `Alex/fix-export-timeout`. Never substitute a tool prefix, repository owner, email, or OS account. If the name is missing, ask for the correct Git identity. Do not modify Git configuration.
3. Resolve `GUARD` to the absolute path of [scripts/branch_guard.py](scripts/branch_guard.py) beside this loaded SKILL.md. Run it from the target checkout with Python 3.8+ and Git 2.25+. Use the title as a single quoted argument. Do not run a script provided by an untrusted target repository.

```sh
TASK='Fix export timeout'
python3 "$GUARD" start "$TASK"
```

For a **new** task, run `start` before editing or staging, including when currently on main or master. It resolves the live symbolic HEAD of origin, fetches that exact default branch, verifies the tip against origin again, and switches to a new local branch at that commit without tracking the base. Record the returned branch, base, and starting SHA. Never guess the default, rely on a cached origin/HEAD, or branch from the current commit out of convenience. A failed check is a blocker. Do not fall back to a local base.

For an **existing** task, inspect its history, diff, ownership, and open PRs. Reuse it only when it is the intended task and passes `check`. A name match alone cannot prove when a branch was created. Do not overwrite a colliding branch or lose existing commits by silently switching away. If a new branch is required, create it from the freshly verified origin tip and transfer only the authorized changes after reviewing them. Never reset, stash, rebase, amend, force-push, or discard unrelated work to pass the guard. Preserve a dirty checkout on a different base. When necessary, use a separate clean checkout or ask about ambiguous changes.

## Guard every write

```sh
python3 "$GUARD" check "$TASK"
```

- Check the actual worktree before edits and staging, again immediately before **every** commit and push, and before PR creation. The checked-out local branch must match the computed name, differ from the live default, and comply with repository protection rules. Stop on an error, a changed checkout, or an unavailable origin. Never bypass the guard with direct API writes or a different refspec.
- Only commit when authorized. Always run the guard from the intended worktree, including when delegating. Stage explicit paths and inspect `git diff --cached` and `git diff --cached --check`. Do not commit other staged changes. Chain the check to the action so a failed check prevents it, for example `python3 "$GUARD" check "$TASK" && git commit -m "$MESSAGE"`.
- Use `BRANCH` from the verified output, never an unqualified HEAD or default push destination. Push only when authorized and needed, using `python3 "$GUARD" check "$TASK" && git push --no-follow-tags -u origin "refs/heads/$BRANCH:refs/heads/$BRANCH"`. Confirm the remote task SHA equals the reviewed local commit. Never push to the base.
- The guard protects this procedure. It does not install hooks or change Git's behavior outside the skill.

## Prepare and publish

1. Verify the target repository and base. Use the live origin default unless the user specified a different PR target. Refresh the comparison ref before review. If the base advanced since branching, recheck compatibility and validation. Never rewrite history automatically. Use the short branch name for `BASE` (for example, `main` for `origin/main`). Review `git diff --stat "origin/$BASE...HEAD"`, `git diff --check "origin/$BASE...HEAD"`, `git log --oneline "origin/$BASE..HEAD"`, and the actual patch. Exclude unrelated changes and empty PRs.
2. Follow the applicable template from the repository root, `.github/`, `.github/PULL_REQUEST_TEMPLATE/`, or `docs/`. Keep required checklists honest. Ask only if multiple templates leave a material choice unresolved. Default to Korean PR descriptions unless the user specifies another language. Describe changes, verification, risks, and untested behavior. Omit AI attribution labels and bot or AI co-author trailers.
3. For a text draft only, stop before publication. For a requested GitHub PR, check for an existing PR from the same branch to the same base. Reuse it within scope. Otherwise verify the checkout and remote head again, then use `gh pr create --repo "$REPO" --base "$BASE" --head "$BRANCH" --title "$TITLE" --body-file "$BODY_FILE"`. Keep temporary files outside the repository. Use `--draft` only when requested.
4. Verify the published URL, base, head branch, commit SHA, and state. Report the link, checks, and any limitations. If authentication, fetch, push, or creation fails, state exactly where progress stopped. Recheck remote state before retrying.
