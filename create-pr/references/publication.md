## Write the PR as a product and decision record

Read the applicable PRD, agreement or task brief, issue, relevant decision records, user clarifications, actual diff, and verification results. Trace each material requirement to evidence. A reviewer should be able to reconstruct what was decided and why without opening the conversation. Include links to accessible primary sources when appropriate, keeping private details and raw customer records out of public repositories.

Fit the following content into the repository template. Keep material decisions explicit even under a short summary.

- **Problem and scope** — who is affected, what fails today, why it matters, the intended user outcome, exclusions and compatibility commitments.
- **Requirements and behavior** — describe the before and after journey, permissions, data rules, defaults, edge cases and failure paths that affect this change. Connect each important requirement to observable acceptance criteria.
- **Decisions and tradeoffs** — for each consequential choice, record the selected behavior, why it fits the constraints, alternatives actually considered, consequences and any unresolved question. Separate confirmed decisions from proposals. Note deliberate departures from the PRD and their approval status.
- **Implementation and risk** — explain the changed boundaries, dependencies, rollout, migration and rollback considerations where relevant. Distinguish implemented behavior from future work.
- **Verification** — map requirements to the actual check, environment, observed outcome, evidence or command, and remaining gap. Distinguish local or simulated results from production evidence.

Before publishing, check the draft against the source requirements, actual diff, and latest verification results. Do not publish private URLs, customer identifiers, or raw incident data without an approved audience. If there is no formal PRD, identify the actual source of intent and reconstruct only what it supports. Do not invent approvals or alternatives. Flag material contradictions before publishing. For a documentation or tooling change, describe the operator workflow and constraints instead of inventing a product story.

## Prepare and publish

1. Verify the target repository and base. Use the live origin default unless the user specified a different PR target. Refresh the comparison ref before review. If the base advanced since branching, recheck compatibility and validation. Never rewrite history automatically. Use the short branch name for `BASE` (for example, `main` for `origin/main`). Review `git diff --stat "origin/$BASE...HEAD"`, `git diff --check "origin/$BASE...HEAD"`, `git log --oneline "origin/$BASE..HEAD"`, and the actual patch. Exclude unrelated changes and empty PRs.
2. Follow the applicable template from the repository root, `.github/`, `.github/PULL_REQUEST_TEMPLATE/`, or `docs/`. Keep required checklists honest. Ask only if multiple templates leave a material choice unresolved. Default to Korean PR descriptions unless the user specifies another language. Describe changes, verification, risks, and untested behavior. Omit AI attribution labels and bot or AI co-author trailers.
3. For a requested GitHub PR, check for an existing PR from the same branch to the same base. Reuse it within scope. Otherwise verify the checkout and remote head again, then use `gh pr create --repo "$REPO" --base "$BASE" --head "$BRANCH" --title "$TITLE" --body-file "$BODY_FILE"`. This command assumes a same-repository head. For an explicitly requested fork PR, verify both repositories, use the qualified head owner and branch, and keep review follow-up read-only. Keep temporary files outside the repository. Use `--draft` only when requested.
4. Verify the published URL, base, head branch, commit SHA, and state. Report the link, checks, and any limitations. If authentication, fetch, push, or creation fails, state exactly where progress stopped. Recheck remote state before retrying.

## Continue with independent review

Respect an explicit publication-only stop first. Otherwise, after verifying a newly opened PR, immediately load `pr-review-loop` through the skill tool or its installed SKILL.md. Check sibling skills relative to the create-pr skill root. Hand off the PR URL, repository, base and head SHAs, stable task title, branch, worktree, requirements, decisions, verification evidence, reviewer choice if known, and exact authorization limits.

Run the independent subagent self-review before requesting reviewers. Distinguish permission to open the PR from permission to fix and push review changes. Follow the authority rules in `pr-review-loop` and carry forward any review mandate already given. If no choice was supplied, ask once after self-review and offer no reviewers. Honor a self-review-only choice. Start the active-session wait cycle only for confirmed reviewers. The agent judges completion from remaining review work, independently of GitHub approval status. If the companion is missing, disclose the gap and perform an independent read-only subagent review only when available and authorized. Never claim that monitoring started or that a missing review passed.

When called by `pr-review-loop` for a fix, return the verified push result directly to the existing loop. Do not ask for reviewers again or start another loop. Honor any explicit user limit on follow-up work.
