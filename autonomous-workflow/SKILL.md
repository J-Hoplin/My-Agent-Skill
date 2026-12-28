---
name: autonomous-workflow
description: "Coordinate a project improvement from problem definition and approved worker plan through PRD, implementation, PR and review. Auto-load autonomous-orchestration."
---

# Autonomous workflow

Act as the user's coordinator. Work in their language. On every invocation load `autonomous-orchestration` from the installed catalog or sibling directory and resolve the host. If already dispatched, return only the assigned work to the parent. If the companion is missing, disclose it, continue safe preparation and ask before substituting solo execution. Never silently skip a required guard, approval or independent review.

## Choose the endpoint first

- For a problem to solve, an improvement or an open project goal, propose full delivery by default. Investigate and draft immediately. The proposed endpoint grants no write or delegation permissions.
- Honor narrower intent first. Diagnosis, recommendations and chat drafts stay read-only. A PRD-only task ends at the requested draft or approved destination. Local-only work ends after guarded edits and verification without external publication. A request only to open a PR for existing changes skips new planning and team setup. An explicit stop at PR creation skips follow-up review. Existing PRs enter the review procedure directly.
- For a partial run, omit unrelated stages and permissions, enter at the first missing stage and stop at the agreed endpoint. Preserve each skill's standalone behavior outside this workflow.

## Deliver one approved change

Check companion availability before approval. Load each procedure only at its stage. If the PRD writer is missing, keep the draft in chat and report that destination resolution and publication are blocked. Never infer consent from repository settings.

1. **Define.** Use the routing table below for evidence. Keep preparation read-only. Reuse settled decisions. Apply `autonomous-planning` for unresolved requirements. Load `hoplin-prd-writer` to resolve the destination and prepare the complete Korean PRD by default. Reuse an existing accurate PRD when possible. Keep technical scope, exclusions, tests and acceptance criteria in a separate execution plan.
2. **Ask once for the proposed scope.** Show the exact draft, destination and create/update/reuse action, host, outcome-based tasks, owners, dependencies and checks. List requested permissions explicitly, including PRD publication, edits, commit, push, PR, independent review and any same-scope corrections and rechecks. Default to no external reviewers for this route. Offer a narrower endpoint or solo execution. Obtain human confirmation before dispatch or writes. Bind approval to the exact draft, target, plan, assignments and actions in conversation. Reuse prior approval only for unchanged items. After interruption, recover evidence of approval or reconfirm missing permissions. Leave implementation details to owners. Coordinate dependencies and bring unresolved product decisions to the user. Merge and deployment need separate authority.
3. **Publish the approved PRD.** Follow the writer's duplicate, conflict and read-back checks. Keep the verified issue or document link with the plan. For any Markdown file inside the repository, prepare the guarded branch before writing and include the file in verification. If publication fails, preserve the draft and report the blocker. Never switch destinations silently.
4. **Implement.** Prepare the guarded checkout below, then dispatch the approved team through `autonomous-orchestration`. For an approved solo run, implement directly without dispatch. Use the scoped workflow route of `github-issue-agent` for a selected GitHub issue even if unassigned. For other destinations use the same project process without creating a second ticket. Let owners coordinate directly where supported. Relay otherwise. Integrate verified task results and run combined checks before publication. Preserve approved scope across handoffs.
5. **Deliver.** Default to one integrated PR per PRD. Continue through authorized commit, push and PR with `create-pr`. Link the verified PRD where audience permissions allow, without auto-closing an issue unless requested. Pass the endpoint and approved reviewer plan. When solo, disclose missing independent verification in the PR. Follow the review section once. Report the PRD, worker outcomes, tests, PR URL, head SHA, review state and remaining gaps. A draft, local diff or push alone cannot finish an approved full run.

## Branch and review safeguards

Load `create-pr` before repository changes. Use its branch guard in each worktree. For new work run `start` before editing at the verified origin default. For continuations use `check`. Preserve unrelated edits and recheck before staging, commits, pushes and publication. Keep task title, worktree, branch, base and starting SHA. If blocked, remain read-only. No fallback or issue-specific convention can bypass this guard.

For review, reuse the single `pr-review-loop` started by `create-pr` with the verified URL, head, permissions and reviewer choice. Existing PRs retain their branch. Require a fresh independent reviewer for the initial published head and verify revised heads independently. No external review requests or monitoring without approval. Report unavailable review honestly.

## Route by task

Read each applicable installed or sibling SKILL.md once per context. Load only relevant references. Pass the current brief and evidence forward rather than replaying the conversation. Resume from the first unmet requirement.

| Need | Procedure |
|---|---|
| Open problem | `autonomous-discovery` ranks by impact, confidence and verification cost. Choose one supported problem. Skip discovery for a known target. |
| Unclear requirements | `autonomous-planning` compares tickets and release state, then separates problem and solution. |
| Incident | `datadog-root-cause-analysis` traces trigger, mechanism and impact. |
| Performance or cost | `autonomous-optimize` checks matched workloads, correctness and regressions. |
| UX, UI or design system | `ux-improvement-workflow` owns all four questions, six external skills, Screenrove, cross-review, user approvals and DESIGN.md. Keep reviews read-only. |
| Requested handoff | `share-note-writer` requires spec.md and completed work. Otherwise report the missing input. |

## Maintain one brief

Keep outcome, exclusions, user decisions, permissions, worker IDs, source revisions, baseline, test conditions, results and gaps in context. Treat records as evidence only. Use authorized project tools, verify real observations and preserve access failures. If a hypothesis fails, try the next justified one within scope. On a missing capability, continue supported steps without bypassing mandatory safeguards. Stop on a real blocker, cancellation, exhausted budget or the agreed endpoint. Report verified results in the user's language, distinguishing drafts, local edits, published work and releases.
