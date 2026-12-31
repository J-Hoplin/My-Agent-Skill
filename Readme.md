# My Agent Skills

Give [autonomous-workflow](autonomous-workflow/SKILL.md) a goal. The agent you talk to coordinates the work. It selects skills for the problem, asks you to approve the plan and delegates **one testable outcome per task**. By default, the team delivers one verified pull request (PR) per product requirements document (PRD).

[Quick start](#quick-start) · [Host](#1-select-the-host) · [Skill selection](#2-choose-the-route) · [Approval](#3-approve-the-prd-and-plan) · [Workers](#4-coordinate-tasks) · [Review](#5-deliver-and-review)

## End-to-end workflow

Follow the path that matches your request. A broad goal starts with discovery. A known problem goes straight to the relevant skill. For an existing PR, skip directly to review.

```mermaid
flowchart TD
    W(["Your goal<br/>autonomous-workflow"]) --> O["autonomous-orchestration<br/>Detect host and scope"]
    O -->|Open goal| D["autonomous-discovery"]
    O -->|Known problem| R{"What needs work?"}
    D --> R
    R -->|Incident| I["datadog-root-cause-analysis"]
    R -->|Performance| F["autonomous-optimize"]
    R -->|Requirements| P["autonomous-planning"]
    R -->|Usability| U["ux-improvement-workflow"]
    I & F & P & U --> A["hoplin-prd-writer<br/>Draft or reuse the PRD"]
    A --> H{"Approve PRD, tasks<br/>and permissions?"}
    H -->|Revise| A
    H -->|Approve| G["Publish or reuse PRD<br/>GitHub issue by default"]
    G -->|github-issue-agent for issues| B["create-pr · Guard branches<br/>Assign approved tasks"]
    B -.->|When useful| Context["autonomous-context<br/>Checkpoints and recovery"]
    B --> T["Task A · Search<br/>Implement and test"]
    B --> X["Task B · Export<br/>Implement and test"]
    T & X --> V["Integrate and verify"]
    V -->|Failed checks| Fix["Return to task owner"]
    Fix --> V
    V -->|Passed| PR["create-pr · Commit, push<br/>and verify the PR"]
    PR --> L["pr-review-loop<br/>Independent review"]
    L -->|Authorized fixes| Fix
    L -->|Complete| Z(["Report results and risks"])
    L -.->|Requested handoff| S["share-note-writer"]
    S --> Z
    classDef core fill:#e6f0ff,stroke:#3973bb,color:#102d52
    classDef human fill:#fff2d5,stroke:#b77611,color:#543100
    classDef done fill:#e4f5ee,stroke:#24755d,color:#124637
    class O,D,B,V core
    class W,H human
    class G,PR,Z done
```

The example uses two independent tasks, device search and filtered export. The [task example](#4-coordinate-tasks) shows how a third task uses both results. **You set the endpoint.** A narrower request skips unrelated steps, even if a downstream skill normally continues.

### Where the workflow stops

| Your request | Last step |
| --- | --- |
| “Investigate only” | Report evidence and a recommendation without editing or publishing. |
| “Write the PRD only” | Show the draft, or publish it to the approved destination if requested. |
| “Keep changes local” | Implement and verify locally. Skip issue publication, push and PR creation. |
| “Stop after opening the PR” | Verify the PR URL and commit, then stop before review. |
| “Review this PR” | Start on the existing PR. A one-time review ends with findings. |

## Quick start

Install or update all 13 repository skills for Codex and Claude Code with Node.js and npm. Omit `-g` for a project-only install.

```sh
npx skills add J-Hoplin/My-Agent-Skill -g -a codex claude-code --skill '*' -y
```

| Client | Try this |
| --- | --- |
| Codex | `$autonomous-workflow Let operators search devices and export the filtered list.` |
| Claude Code | `/autonomous-workflow Let operators search devices and export the filtered list.` |

To start with discovery, try `$autonomous-workflow Find where operators lose the most time managing devices and improve it.`

Repository edits require Git 2.25+, Python 3.8+ and access to `origin`. For UI/UX work, [set up the six external skills and Screenrove MCP](ux-improvement-workflow/references/install.md) separately.

## 1. Select the host

[autonomous-orchestration](autonomous-orchestration/SKILL.md) loads automatically. It checks where the conversation is running. For example, Codex inside Orca uses Orca Workers. Standalone Codex uses native subagents.

```mermaid
flowchart TD
    H{"Active host?"} -->|Orca| O["Orca Workers"]
    H -->|Codex or Claude Code| N["Native subagents"]
    H -->|Other| A{"Verified adapter?"}
    A -->|Yes| E["Load adapter"]
    A -->|No| C["Verify host capabilities"]
    C -->|Supported and approved| E2["Create and validate skill"]
    E2 --> E
    C -->|Unavailable or declined| Solo["Ask before solo execution"]
    O & N & E --> Plan["Propose workers<br/>and wait for approval"]
```

- [Orca](autonomous-orchestration/references/orca.md) tracks real Tasks and Dispatch IDs. Every assigned role, including read-only verification, QA and review, needs a distinct direct child under the coordinator in the left sidebar (하위 N개). Reuse eligible sessions and verify both the parent link and the visible row. A chat count alone cannot establish placement. The review target keeps its original path, revision and in-scope local changes.
- [Codex and Claude Code](autonomous-orchestration/references/native.md) use the host’s visible child agents and status reports.
- [Other hosts](autonomous-orchestration/references/new-host.md) need a verified way to dispatch visible workers and collect results. Creating a skill and launching workers require separate approvals. If delegation is unavailable, the coordinator offers solo execution and reports any missing independent review.

## 2. Choose the route

A skill defines a procedure. A worker can use several skills. The coordinator passes evidence between them and skips decisions already settled.

```mermaid
flowchart TD
    D["autonomous-discovery<br/>Where is time lost?"] -->|Failures after release| I["datadog-root-cause-analysis"]
    D -->|Slow response| F["autonomous-optimize"]
    D -->|Missing capability| P["autonomous-planning"]
    D -->|Confusing controls| U["ux-improvement-workflow"]
    I -->|Confirmed bottleneck| F
    U -->|Unclear user needs| P
    F -->|Baseline and checks| A["PRD and task plan"]
    I -->|Other confirmed cause| A
    P -->|Requirements| A
    U -->|Design decisions| A
```

| Example request | First step | What follows |
| --- | --- | --- |
| “Find the biggest obstacle for operators.” | [autonomous-discovery](autonomous-discovery/SKILL.md) ranks problems by impact, evidence and cost to verify. | Pick one supported problem, then follow its route below. |
| “Search started timing out after a release.” | [datadog-root-cause-analysis](datadog-root-cause-analysis/SKILL.md) compares logs, traces and deployments in the same environment and time window. | Trace the failure to its cause. Move to optimization if the evidence identifies a bottleneck. |
| “Device search is slow.” | [autonomous-optimize](autonomous-optimize/SKILL.md) measures a representative workload. | After approval, change one cause at a time and compare latency, results and errors against the baseline. |
| “Operators need filtered exports.” | [autonomous-planning](autonomous-planning/SKILL.md) compares needs with existing issues and released behavior. | Separate requirements from implementation tasks and define a check for each outcome. |
| “Operators can’t find the export action.” | [ux-improvement-workflow](ux-improvement-workflow/SKILL.md) examines the screen, users, decisions and visibility of key information. | For design work, inspect `DESIGN.md` and Screenrove references. Confirm the direction before updating the system. Build a mockup only on request. |

### How much coordination does a task need?

The coordinator proposes the smallest plan that meets your goal. An approved independent review remains separate even when the coordinator implements a small change.

| Mode | Example | Default |
| --- | --- | --- |
| Focused | Correct a label and check the screen | Coordinator implements directly. Keep progress in chat. |
| Standard | Add an export with API and UI changes | Keep related edits with one owner. Save milestones if a handoff is likely. |
| Coordinated | Link registration, inventory and control services | Parallelize independent tasks and checkpoint dependencies. Other repositories send their results to the coordinator. |

The mode can change when dependencies emerge. Additional agents, expanded permissions and resource removal need approval.

## 3. Approve the PRD and plan

[hoplin-prd-writer](hoplin-prd-writer/SKILL.md) prepares a Korean PRD by default. The coordinator keeps implementation details and acceptance checks in a separate task plan.

```mermaid
flowchart TD
    Dest["Resolve the PRD destination"] -->|GitHub| Search{"Matching open issue?"}
    Search -->|One| Reuse["Preserve the existing issue"]
    Search -->|Several| Select["Ask which issue to use"]
    Select --> Reuse
    Search -->|None| New["Propose a new issue"]
    Dest -->|Other destination| Other["Verify the document or ticket"]
    Reuse & New & Other --> Plan["Show exact draft, target,<br/>tasks and permissions"]
    Plan --> H{"Your approval"}
    H -->|Revise| Plan
    H -->|Approve| Check["Recheck for conflicts"]
    Check -->|Changed| Plan
    Check -->|Clear| Go["Publish or reuse PRD<br/>and verify the result"]
```

**Destination.** The [destination](hoplin-prd-writer/references/destination.md) follows this priority order. A one-time request overrides the project setting shared by linked worktrees, which overrides your account setting. The fallback is GitHub Issues in the current repository. A failed search does not establish that no issue exists. A closed match needs a decision before creating a duplicate.

**One approval** can cover the exact PRD, task owners, dependencies, workspaces, tests, commit, push, PR, independent review and fixes within scope. If the cause is uncertain, the plan specifies what evidence would justify a conditional fix. Changed requirements or expanded permissions go back to you.

## 4. Coordinate tasks

The coordinator groups work by outcome and proposes the smallest team that can deliver it. For an approved GitHub issue, [github-issue-agent](github-issue-agent/SKILL.md) works only on that issue. For other destinations, the coordinator uses the project’s implementation process without creating another ticket.

Each worker owns a testable outcome across the UI, API and tests. The coordinator decides what can run next after every result, failure or wakeup. It starts unblocked tasks, sends failed checks back to their owners and keeps unrelated work moving.

In the device example, search and export share an existing filter format but edit different files. They can run in parallel. A change that depends on both results waits for integration.

```mermaid
flowchart TD
    C["Coordinator<br/>Approved device PRD"] --> A["A · Search devices<br/>Branch A + worktree A"]
    C --> B["B · Export filtered devices<br/>Branch B + worktree B"]
    A -->|Patch and tests| I["Combine both patches<br/>on the integration branch"]
    B -->|Patch and tests| I
    I --> D["C · Add export to search<br/>after both tasks pass"]
    D --> V["Verify exported IDs match<br/>the search results"]
    V -->|Pass| PR["Publish one integrated PR"]
    classDef coordinator fill:#e6f0ff,stroke:#3973bb,color:#102d52
    classDef worker fill:#e4f5ee,stroke:#24755d,color:#124637
    class C,I,V,PR coordinator
    class A,B,D worker
```

### How workers resolve a mismatch

```mermaid
sequenceDiagram
    participant C as Coordinator
    participant A as A · Search
    participant B as B · Export
    C->>A: Implement device search
    C->>B: Export matching devices
    B->>A: Does an empty filter match all devices?
    A-->>B: Yes. Use the existing filter test case.
    A-->>C: Search patch and test results
    B-->>C: Export patch and test results
    Note over C,B: After integration, compare exported IDs with search results
    opt Export omits matching devices
        C->>B: Reproduce the mismatch and fix the export
        B-->>C: Revised patch and regression test
        Note over C,B: Coordinator integrates the fix and reruns checks
    end
```

- **Communication.** Workers consult affected peers directly when supported and report agreed changes to the coordinator. Otherwise the coordinator relays the question and answer.
- **Isolation.** Independent writers use [separate local branches and worktrees](create-pr/SKILL.md#before-editing) from the latest default branch on `origin`. Dependent or overlapping changes run sequentially on the integration checkout. Only the coordinator commits and pushes. When needed, the coordinator creates isolated checkouts with the [branch guard](create-pr/scripts/branch_guard.py).
- **Recovery.** If a worker stalls, the coordinator [checks its status and changes](autonomous-orchestration/references/recovery.md) while unrelated work continues. If approved up front, an inactive worker or reviewer that cannot resume may be replaced once with the same permissions. On resume, the coordinator checks existing work and asks only for missing approvals.

### Context and recovery

[autonomous-context](autonomous-context/SKILL.md) keeps a concise local record when checkpointing is approved. The coordinator saves decisions and task status. Each authorized writer can update its own task note. Read-only reviewers send evidence back to the coordinator.

Records live under `<git-common-dir>/my-agent-skills/runs/<run-id>/` in the standard Git layout. Linked worktrees share the records. Normal commits and pushes exclude them. Other clones need their own handoff. [Checkpoint commands](autonomous-context/references/checkpoints.md) list active runs and recover a specific run without loading the full conversation.

The compact `resume` view includes open tasks, transitive dependencies, retained evidence and summaries. Completed records stay available by ID. For example, include an earlier review with `--include review` when the task ID is `review`. Check live Git and worker state before acting.

When the host reports context usage, the coordinator narrows reads at 50%, prepares a handoff at 70% and considers native compaction or an approved session change at 85%. Otherwise it uses task milestones. On resume it verifies the checkout, workers and permissions before continuing.

## 5. Deliver and review

[create-pr](create-pr/SKILL.md) checks the integration branch again before staging, committing, pushing and opening the PR. The coordinator links the approved PRD where permitted and verifies the remote commit and PR URL. The independent reviewer checks the published revision without editing it.

```mermaid
flowchart TD
    V["Integrated checks pass"] --> PR["create-pr<br/>Open or update one PR"]
    PR -->|PR only| End(["Report results"])
    PR -->|Full run| R["pr-review-loop<br/>Check the published commit"]
    E["Existing PR review request"] --> R
    R -->|Read-only review| End
    R -->|Authorized fix| Owner["Return finding to task owner"]
    Owner --> Test["Integrate, retest and push<br/>to the same PR"]
    Test --> R
    R -->|No outstanding fixes| Choice{"External follow-up<br/>requested?"}
    Choice -->|No| End
    Choice -->|Yes| Monitor["Check selected reviewers’ feedback"]
    Monitor -->|Actionable feedback| R
    Monitor -->|No further checks needed| End
```

[pr-review-loop](pr-review-loop/SKILL.md) finishes after independent review by default in this workflow. If requested, [external follow-up](pr-review-loop/references/external-review.md) runs in the active session every 15 minutes for up to 24 hours by default. Merge and deployment require separate permission.

The final report includes the PRD location, task outcomes, tests, PR URL, verified commit, review findings and remaining risks. For a requested team handoff, [share-note-writer](share-note-writer/SKILL.md) uses completed work and the task’s `spec.md`.

### After delivery

- [Resource cleanup](autonomous-orchestration/references/finish.md) checks ownership and pending work before releasing approved resources. The Git preflight only inspects a specific worktree. It never deletes files or closes sessions.
- [Usage measurement](autonomous-context/references/usage.md) reports aggregate token counts from explicitly selected provider logs and a time range. Compare similar completed tasks, count Orca sessions only once and include handoff overhead.

## Regression checks

Run `python3 -B -m unittest discover -s tests -v` with Git and Python 3.9+. The same offline suite runs on pull requests and pushes to main. It checks CLI behavior, skill discovery, documentation links and seven recovery workloads covering scale, concurrency, dependencies, multiple repositories and interrupted work. Optional model checks cover 40 decisions across seven suites, paired policy and control trials, and three action replays in disposable Git repositories. See [benchmark baselines and model evaluation](benchmarks/README.md) for limits, release checks and instructions for comparing agent decisions.
