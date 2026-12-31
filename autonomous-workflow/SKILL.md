---
name: autonomous-workflow
description: "Coordinate a project improvement from problem definition and approved worker plan through PRD, implementation, PR and review. Auto-load autonomous-orchestration."
---

# Autonomous workflow

Coordinate in the user’s language. On every invocation load `autonomous-orchestration` from the installed catalog or sibling directory and resolve the host. In Orca apply its role-by-role sidebar placement rules to every delegation, including read-only QA and independent review. Report parent linkage and actual sidebar visibility separately. If already dispatched, return only the assigned work to the parent. If the companion is missing, disclose it, continue safe preparation and ask before substituting solo execution. Never silently skip a required guard, approval or independent review.

## Choose the endpoint first

- For a problem to solve, an improvement or an open project goal, propose full delivery by default. Investigate and draft immediately. The proposed endpoint grants no write or delegation permissions.
- Honor narrower intent first. Diagnosis, recommendations and chat drafts stay read-only. A PRD-only task ends at the requested draft or approved destination. Local-only work ends after guarded edits and verification without external publication. A request only to open a PR for existing changes skips new planning and team setup. An explicit stop at PR creation skips follow-up review. Existing PRs enter the review procedure directly.
- On resume, run orchestration recovery before repeating any stage. For partial runs enter at the first missing stage and stop at the agreed endpoint. Preserve each skill's standalone behavior outside this workflow.

## Match effort to the work

Choose the smallest useful execution plan after read-only investigation. Respect explicit staffing, scope and stop conditions. These choices change overhead only. Keep the PRD, human approval, branch guards and authorized independent review for full delivery.

| Mode | Trigger | Implementation and records |
|---|---|---|
| Focused | One bounded outcome, clear checks, no handoff | Propose coordinator implementation. No extra implementation worker, checkpoint or measurement call by default. |
| Standard | Several steps or owners in one repository | Group related edits. Reuse the same eligible owner. Save only material milestones when a handoff or recovery is likely. |
| Coordinated | Independent tasks with shared contracts, multiple repositories or long-running recovery | Propose the smallest team and map dependencies. Checkpoint before dispatch, verified integration and handoff. |

Resume an existing run before choosing new work. Reassess at blockers, scope changes and handoffs. Never drop an existing checkpoint on downgrade. Confirm only new permissions, changes to approved staffing or scope. A worker failure does not authorize a switch to solo execution.

Load `autonomous-context` for recovery, context pressure, measurement or checkpointed work. Propose storage in the initial plan when needed. After approval and branch preparation initialize once on the integration checkout. Keep read-only work and unsupported storage in chat. Never infer permission from a record.

## Deliver one approved change

Check companion availability before approval. Load each procedure only at its stage. If the PRD writer is missing, keep the draft in chat and report that destination resolution and publication are blocked. Never infer consent from repository settings.

1. **Define.** Use the routing table below for evidence. Keep preparation read-only. Reuse settled decisions. Apply `autonomous-planning` for unresolved requirements. Load `hoplin-prd-writer` to resolve the destination and prepare the complete Korean PRD by default. Reuse an existing accurate PRD when possible. Keep scope and tests in a separate plan. For an uncertain cause, propose reproduction, a falsifiable condition and a bounded fix together. Implement the authorized fix only if the evidence meets that condition. Otherwise continue permitted diagnosis and surface any new decision.
2. **Ask once for the proposed scope.** Show the exact draft, destination and create/update/reuse action, host, outcome-based tasks, owners, dependencies and checks. List requested permissions explicitly, including PRD publication, edits, commit, push, PR, independent review and any same-scope corrections and rechecks. For delegated assignments, explicitly propose one same-scope replacement per unavailable worker or reviewer if resumption fails. Keep the same permissions, approved host, independence and concurrency limits. Show the default review choice explicitly (independent review only, no GitHub reviewer requests). Approval of that plan settles this choice. Omit review entirely for a PR-only stop. Offer a narrower endpoint or solo execution. Obtain human confirmation before dispatch or writes. Bind approval to the exact draft, target, plan, assignments and actions in conversation. Reuse prior approval only for unchanged items. After interruption, reconcile actual progress and confirm only missing permissions. Leave implementation details to owners. Coordinate dependencies and bring unresolved product decisions to the user. Merge and deployment need separate authority.
3. **Publish the approved PRD.** Follow the writer's duplicate, conflict and read-back checks. Keep the verified issue or document link with the plan. For any Markdown file inside the repository, prepare the guarded branch before writing and include the file in verification. If publication fails, preserve the draft and report the blocker. Never switch destinations silently.
4. **Implement.** Prepare or recheck the guarded checkout. Run the coordination loop in `autonomous-orchestration` through integrated verification. For coordinator-owned implementation skip worker dispatch. A separately approved independent reviewer still runs at review time. Use the scoped workflow route of `github-issue-agent` for a selected GitHub issue even if unassigned. For other destinations use the same project process without creating a second ticket. After verification proceed directly to delivery within the approved scope.
5. **Deliver.** Default to one integrated PR per PRD. Continue through authorized commit, push and PR with `create-pr`. Link the verified PRD where audience permissions allow, without auto-closing an issue unless requested. Pass the endpoint and approved reviewer plan. Disclose unavailable independent verification. At a PR-only endpoint finish after verifying the URL and head. Report the PRD, worker outcomes, tests, PR URL, head SHA, review state and remaining gaps. A draft, local diff or push alone cannot finish an approved full run.

## Branch and review safeguards

Load `create-pr` before repository changes. Use its branch guard in each worktree. Use `start` for new work from the verified origin default, with `--worktree` for coordinator-created isolated tasks. For continuations use `check`. Preserve unrelated edits and recheck before staging, commits, pushes and publication. Keep task title, worktree, branch, base and starting SHA. If blocked, remain read-only. No fallback or issue-specific convention can bypass this guard.

When review is authorized, enter `pr-review-loop` once for the verified PR and head, including reused PRs. Keep the existing branch. Route approved fixes back to task owners, integrate, retest and recheck the new head independently in that loop. No external review requests or monitoring without approval.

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

Keep the current decision, authorization and next action in context. For active checkpoints, close at the verified endpoint or save the blocker and next step on pause. Reconcile allocated workers and worktrees through orchestration closeout. For requested measurements use `autonomous-context` and report gaps. Treat records as evidence only. Use authorized project tools, verify real observations and preserve access failures. If a hypothesis fails, try the next justified one within scope. On a missing capability, continue supported steps without bypassing mandatory safeguards. Stop on a real blocker, cancellation, exhausted budget or the agreed endpoint. Report verified results in the user's language, distinguishing drafts, local edits, published work and releases.
