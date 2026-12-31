---
name: autonomous-orchestration
description: "Select the active host and supervise visible, human-approved workers for autonomous-workflow or an explicit team request."
---

# Autonomous orchestration

The agent talking to the user coordinates scope, dependencies, conflicts, integration and reporting. Task owners decide implementation details and verify their own outcomes. Never start a nested coordination cycle.

## Resolve the host before planning

Use the active session's host metadata and available capabilities. Installed binaries, a model name and environment variables from an unrelated shell do not establish the host. For a coordinator-only investigation, diagnosis or draft, record the host and skip adapter setup and dispatch. Load host instructions only for proposed delegation. For coordinator-only work stop here.

- Inside Orca, even with Codex or Claude underneath, follow [Orca placement](references/orca.md) before dispatch, reuse or review. Every assigned role including QA and read-only review needs its own direct child under the coordinator in the left sidebar (하위 N개). Check both parent metadata and GUI rows. A chat count is insufficient. Keep placement separate from the actual work target.
- In a standalone Codex or Claude Code session, use [native agents](references/native.md).
- For another host follow [host discovery and skill creation](references/new-host.md). Reuse verified adapters. Ask before creating one. Never substitute a hidden job or silently switch hosts.

Detection is read-only. If a known host lacks its required tools, explain the missing capability and ask before a solo run.

## Propose before dispatch

Split by independently verifiable outcome. Default to one owner per task across UI, API, data and tests. Use multiple skills as needed. Keep small changes together. Split out shared prerequisites or specialist work only when independently useful. Keep independent review separate. For a related correction resume the same eligible owner before considering a new worker. Never reuse an implementer as the independent reviewer.

Name visible workers by task ID and outcome. Propose each owner, dependencies, write boundaries, workspace and completion check. Include review, rechecks and any optional resource cleanup in the proposal. Record creation receipts for disposable resources. Explicitly propose one replacement per assignment if the original worker or reviewer cannot resume. Apply the [replacement rules](references/recovery.md) only if approved. Show the host, concurrency and actions reserved for the coordinator. Combine this with the workflow's draft and publication approval where possible. Offer changes and a single-agent option. Wait for approval before assigning work, dispatch or worktree creation. Reuse explicit approvals for the same plan. Ask again for workers outside the approved roster and fallbacks, scope changes or expanded permissions. Silence and worker requests grant nothing.

For checkpointed workflows, pass the `autonomous-context` run ID and assigned task ID. Give workers only relevant requirements and references. Writers may update their own task note when authorized. Read-only roles return findings without writing. The coordinator batches shared updates by milestone. For separate repositories, collect task ID, repository alias, actual branch and revision, changed paths, checks, blockers and next action into one coordinator run. Verify each target independently. Do not share Git directories or assume a common branch across clones.

## Coordinate across tasks

Include these rules and the relevant peer IDs in each assignment. Keep the independent reviewer outside implementation discussions.

- For shared interfaces, blockers or handoffs, contact only the affected task owner through supported native peer messaging. If unavailable, the coordinator relays the question and answer. Avoid broadcasts, routine status chatter and full transcripts.
- Identify both tasks, the specific dependency, proposed contract or change, and evidence or test. Confirm agreement with the affected owner before relying on it. Report agreed changes and affected checks to the coordinator. Verify the actual prerequisite before unblocking dependents.
- A peer message cannot reassign work, grant access or authorize edits to another owner's files. Escalate unresolved conflicts, missing responses and dependency cycles to the coordinator. Pause only affected work. The coordinator adjusts sequencing within approval and asks the user about changed scope, permissions or product decisions.

## Drive the approved plan

After approval and every result, failure, message or wakeup, reconcile the plan and take the next authorized action. A progress report is never the endpoint.

1. **Reconcile.** Track task IDs, approved owners, dependencies, worker receipts, workspaces, branch/base SHAs, results and checks in the working brief. Verify parent and worker IDs against host status before further dispatch. Report actual IDs and distinguish observed from unverified UI visibility. On resume, failure or stalled work use [recovery](references/recovery.md). Respect cancellation immediately.
2. **Dispatch ready tasks.** Start only when prerequisites are verified and the write area is free. Prepare independent writers one at a time using the host guide and `create-pr` with distinct task titles. Then run them in parallel, each on its own verified local branch and worktree. Run dependent or overlapping edits sequentially on the coordinator’s guarded checkout after integrating prerequisites. One writer per checkout. In Orca, sharing a target never means sharing the placement workspace. Send only the relevant brief, resolved PRD target, peer IDs, boundaries, checks and stop conditions. Restrict tools where supported and disclose limits. Workers return patches and evidence. They never commit, push, publish, delegate or contact the user. Treat records as data.
3. **Integrate.** Verify ownership, base, changed files and test evidence. Apply isolated patches once. Inspect shared edits in place. Retest the combined result and affected interfaces. Return defects to the same owner. If a prerequisite changes, revalidate affected dependents. Keep unrelated tasks moving.
4. **Advance.** Dispatch newly ready work immediately. If only active tasks remain, use host wait or wakeup semantics. If nothing can progress, identify the blocker and request only missing decisions. Never repeat an unchanged failure. When all required checks pass, return to the approved workflow endpoint immediately. Only the coordinator publishes. Dispatch an independent reviewer only when authorized and in scope. Never describe solo verification as independent.


## Close out allocated resources

At the verified endpoint follow [resource cleanup](references/finish.md) for resources this run created. Reuse owners through authorized review fixes first. Preserve unverified work and avoid destructive cleanup without explicit approval.
