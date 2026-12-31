# My Agent Skills

[autonomous-workflow](autonomous-workflow/SKILL.md) coordinates 13 skills for Codex and Claude Code. Describe a problem or ask the agent to find one. It investigates, shows you a plan and asks for approval before making changes or starting workers.

**The default outcome is one pull request (PR) per product requirements document (PRD), with an independent review.** You can stop at a diagnosis, a draft, verified local changes or PR creation.

[Quick start](#quick-start) · [Workflow](#end-to-end-workflow) · [Skill selection](#how-the-coordinator-chooses-skills) · [Approval](#what-you-approve) · [Workers](#how-tasks-run) · [Recovery](#resuming-work) · [Review](#review-and-delivery)

## Quick start

Install or update the repository skills for both clients with Node.js and npm. Omit `-g` to install in the current project only.

```sh
npx skills add J-Hoplin/My-Agent-Skill -g -a codex claude-code --skill '*' -y
```

For a full installation or UI/UX work, follow the [setup guide](ux-improvement-workflow/references/install.md) for six external skills and Screenrove MCP. The command above covers this repository only.

### Try it in your project

| Client | Example |
| --- | --- |
| Codex | `$autonomous-workflow Find where operators lose time managing devices. Investigate only.` |
| Claude Code | `/autonomous-workflow Let operators search devices and export exactly the filtered results.` |

Use either example with either client. Start the skill name with `$` in Codex or `/` in Claude Code. Repository edits require Git 2.25+, Python 3.8+ and access to `origin`. Publishing issues or PRs also requires GitHub access.

## End-to-end workflow

The agent you talk to is the **coordinator**. It selects the procedures (skills), assigns approved tasks to agents (workers) and verifies the combined result. A single worker can use several skills.

```mermaid
flowchart TD
    W(["autonomous-workflow"]) --> O["autonomous-orchestration<br/>Identify host and scope"]
    O -->|Open goal| D["autonomous-discovery"]
    O -->|Known target| R{"What needs work?"}
    D --> R
    R -->|Incident| I["datadog-root-cause-analysis"]
    R -->|Performance| F["autonomous-optimize"]
    R -->|Requirements| P["autonomous-planning"]
    R -->|Usability| U["ux-improvement-workflow"]
    I & F & P & U --> A["hoplin-prd-writer<br/>Draft or reuse the PRD"]
    A --> H{"Approve the plan?"}
    H -->|Revise| A
    H -->|Approve| G["Publish or reuse the PRD<br/>Guard the task branch"]
    G --> T["Implement and test<br/>github-issue-agent for issues"]
    T -.->|If needed| C["autonomous-context<br/>Save progress"]
    T --> V["Integrate and verify"]
    V -->|Failed checks| T
    V -->|Passed| PR["create-pr<br/>Push and verify the PR"]
    PR --> L["pr-review-loop<br/>Independent review"]
    L -->|Approved fixes| T
    L -->|Complete| Z(["Report results and risks"])
    L -.->|Requested handoff| S["share-note-writer"]
    S --> Z
    classDef core fill:#e6f0ff,stroke:#3973bb,color:#102d52
    classDef human fill:#fff2d5,stroke:#b77611,color:#543100
    classDef done fill:#e4f5ee,stroke:#24755d,color:#124637
    class O,D,G,V core
    class W,H human
    class PR,Z done
```

### Where the workflow stops

| Add this to your request | What you get |
| --- | --- |
| “Investigate only” | Evidence and a recommendation. No edits or publication. |
| “Write the PRD only” | A draft in chat, or publication to an approved destination if requested. |
| “Keep changes local” | Verified edits without issue creation, push or PR. |
| “Stop after opening the PR” | The verified PR URL and commit, before review. |
| “Review this PR” | Findings on the existing PR. No new branch or PR. |

## How the coordinator chooses skills

A broad goal starts with [autonomous-discovery](autonomous-discovery/SKILL.md), which weighs impact, strength of evidence and verification cost. A known problem goes straight to the relevant skill. You can also invoke a single skill directly.

| What you observe | First skill | How the work continues |
| --- | --- | --- |
| Search started timing out after a release | [datadog-root-cause-analysis](datadog-root-cause-analysis/SKILL.md) | Compare logs, traces and deployments. If a slow query explains the failure, measure it with `autonomous-optimize`. |
| Search is slow under load | [autonomous-optimize](autonomous-optimize/SKILL.md) | Establish a baseline. After approval, compare speed, errors and return values on the same workload. |
| Operators need filtered exports | [autonomous-planning](autonomous-planning/SKILL.md) | Check existing issues and released behavior. Define the user outcome and how to verify it. |
| Operators cannot find the export button | [ux-improvement-workflow](ux-improvement-workflow/SKILL.md) | Review the user journey and visibility of controls. For design work, consult `DESIGN.md` and Screenrove before agreeing on a direction. |

<details>
<summary>See how evidence connects the four routes</summary>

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

</details>

## What you approve

[hoplin-prd-writer](hoplin-prd-writer/SKILL.md) drafts a Korean PRD by default. The coordinator checks for an existing GitHub issue in the current repository and shows you the exact draft, destination and proposed action. You can [change the destination](hoplin-prd-writer/references/destination.md) for one request, a project or your account, in that order of priority.

One approval can cover the PRD and a separate execution plan with task owners, workspaces, dependencies, checks, commit, push, PR and review fixes. If the cause is uncertain, the plan describes the evidence needed before applying a fix. A changed draft, new destination or expanded scope requires renewed approval for the affected work.

<details>
<summary>See how the coordinator handles duplicate issues and changes before publication</summary>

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

</details>

## How tasks run

The coordinator chooses the smallest team that can deliver the outcome. For a selected GitHub issue, [github-issue-agent](github-issue-agent/SKILL.md) handles only that issue. Each owner covers the UI, API and tests needed for their task.

| Mode | Example | Execution |
| --- | --- | --- |
| Focused | Correct a label | The coordinator implements and verifies directly. Progress stays in chat. |
| Standard | Add a filtered export | One owner handles related changes. Save milestones if a handoff is likely. |
| Coordinated | Connect search and export across services | Independent tasks run in parallel. The coordinator tracks dependencies and combines results. |

### Where workers appear

[autonomous-orchestration](autonomous-orchestration/SKILL.md) selects the worker mechanism from the active host. Inside [Orca](autonomous-orchestration/references/orca.md), each role, including QA and review, gets a direct child workspace under the coordinator in the left sidebar (`하위 N개`). The coordinator verifies the parent link and the visible row separately.

[Standalone Codex and Claude Code](autonomous-orchestration/references/native.md) use native subagents. On [other hosts](autonomous-orchestration/references/new-host.md), the coordinator checks for an existing adapter. Creating an adapter, dispatching workers and switching to solo execution each require authorization.

<details>
<summary>See how the coordinator selects the host and handles missing capabilities</summary>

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

</details>

### Example: search and export

Search and export can run in parallel when they share an existing filter format and edit separate files. Each writer gets a [guarded branch and worktree](create-pr/SKILL.md#before-editing) from the latest default branch on `origin`. The coordinator integrates both changes before connecting the export button to the search screen.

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

Workers agree on shared behavior directly when the host supports it. Otherwise the coordinator relays questions. If the exported IDs differ from the search results, the coordinator returns the mismatch to the owner and reruns the combined checks after the fix.

<details>
<summary>See the exchange between the search and export workers</summary>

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

</details>

## Resuming work

For approved checkpoints, [autonomous-context](autonomous-context/SKILL.md) stores decisions, task status and handoff notes under `<git-common-dir>/my-agent-skills/runs/<run-id>/`. Linked worktrees share these records. They stay out of normal commits and pushes. Workers in other clones return their results to the coordinator.

- **Long sessions.** When the host reports context usage, the coordinator narrows reads at 50%, prepares a handoff at 70% and considers native compaction or an approved session change at 85%. Otherwise it uses task milestones.
- **Interrupted work.** The [compact resume view](autonomous-context/references/checkpoints.md) loads unfinished tasks, their dependencies and retained evidence. The coordinator checks live files, revisions, worker activity and permissions before continuing.
- **Unavailable workers.** Unrelated tasks continue. If the original worker cannot resume and is confirmed inactive, an [approved replacement](autonomous-orchestration/references/recovery.md) can take over once with the same permissions.

## Review and delivery

Only the coordinator commits and pushes. [create-pr](create-pr/SKILL.md) checks the branch before edits and publication, links the PRD where permitted and verifies the PR URL and commit.

For full delivery, [pr-review-loop](pr-review-loop/SKILL.md) assigns an independent read-only reviewer. The reviewer checks the actual change against the requirements and test evidence. Approved fixes return to the owner for verification and another review of the updated commit on the same PR.

<details>
<summary>See review, correction and optional external follow-up</summary>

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

</details>

The coordinator reports task outcomes, checks, the PRD and PR links, review findings and remaining risks. If requested, [share-note-writer](share-note-writer/SKILL.md) prepares team notes from the completed changes and the task’s `spec.md`.

[External review follow-up](pr-review-loop/references/external-review.md) runs only on request, in the active session. The default is every 15 minutes for up to 24 hours. [Resource removal](autonomous-orchestration/references/finish.md), merging and deployment require separate permission.

## Contributing

Run `python3 -B -m unittest discover -s tests -v` with Git and Python 3.9+. GitHub Actions runs the same offline checks on PRs and pushes to `main`. See the [benchmark guide](benchmarks/README.md) for optional model evaluations and the [usage guide](autonomous-context/references/usage.md) for local token measurement.
