# My Agent Skills

Give [autonomous-workflow](autonomous-workflow/SKILL.md) a goal. The agent you talk to becomes the **coordinator**. It investigates the problem, proposes a plan for your approval, then manages the work through one verified pull request and independent review.

[End-to-end workflow](#end-to-end-workflow) · [Task coordination](#how-the-coordinator-runs-tasks) · [Skill guide](#which-skills-run-when)

## Quick start

Install or update all 12 repository skills for Codex and Claude Code with Node.js and npm. Omit `-g` for a project-only install.

```sh
npx skills add J-Hoplin/My-Agent-Skill -g -a codex claude-code --skill '*' -y
```

| Client | Try this |
| --- | --- |
| Codex | `$autonomous-workflow Let operators search devices and export the filtered list.` |
| Claude Code | `/autonomous-workflow Let operators search devices and export the filtered list.` |

For an open goal, try `$autonomous-workflow Find where operators lose the most time managing devices and improve it.`

Repository edits require Git 2.25+, Python 3.8+ and access to `origin`. For UI/UX work, [set up the six external skills and Screenrove MCP](ux-improvement-workflow/references/install.md) separately.

## End-to-end workflow

Invoke `autonomous-workflow` once. It loads [autonomous-orchestration](autonomous-orchestration/SKILL.md) automatically, detects the active host and determines where you want the work to stop. The full workflow below starts with a problem and ends with a verified pull request (PR) and independent review.

```mermaid
flowchart TD
    Goal["Your goal"] --> Start["Detect host and scope"]
    Start -->|Open goal| Discover["Rank problems by impact<br/>and strength of evidence"]
    Start -->|Known problem| Define["Check current behavior,<br/>related issues and gaps"]
    Discover --> Define
    Define --> Plan["Draft PRD and propose<br/>tasks, owners and tests"]
    Plan --> Approval{"Your approval"}
    Approval -->|Revise| Plan
    Approval -->|Proceed| Issue["Publish or reuse PRD<br/>in GitHub Issues by default"]
    Issue --> Work["Prepare branches and<br/>assign approved tasks"]
    Work --> Build["Workers implement and test"]
    Build --> Verify["Integrate and run checks"]
    Verify -->|Fail| Fix["Owner corrects the issue"]
    Fix --> Verify
    Verify -->|Pass| PR["Commit, push and verify<br/>one PR per PRD"]
    PR -->|Full run| Review["Independent review<br/>of the published commit"]
    Review -->|Authorized fix| Fix
    Review -->|Complete| Report["Report results and gaps"]
    PR -->|PR only| Report
    classDef human fill:#fff2d5,stroke:#b77611,color:#543100
    classDef delivery fill:#e4f5ee,stroke:#24755d,color:#124637
    class Goal,Approval human
    class Issue,PR,Report delivery
```

**Before approval**, the coordinator investigates without making changes. It shows you the complete product requirements document (PRD), where it will be published, and a separate execution plan covering dependencies, workers, checks and permissions. If the cause is uncertain, the plan can specify what evidence would justify a particular fix.

**After approval**, the coordinator continues through the agreed steps without asking again. It defaults to a Korean PRD in a matching or new GitHub issue in the current repository. You can [override the destination](hoplin-prd-writer/references/destination.md) for one task, a project or your account. A changed draft, destination, scope or permission requires renewed approval for the affected work.

**At delivery**, you get the PRD link or path, task outcomes, test results, PR URL, verified commit, review findings and remaining risks. Approved corrections go back to the owner for a fix, retest and recheck on the same PR. The reviewer must be independent of implementation. Requests for external reviewers, merging and deployment need separate authorization.

### Where the workflow stops

| Your request | Last step |
| --- | --- |
| “Investigate only” | Report evidence and a recommendation without editing or publishing. |
| “Write the PRD only” | Show the draft, or publish it to the approved destination if requested. |
| “Keep changes local” | Implement and verify locally. Skip issue publication, push and PR creation. |
| “Stop after opening the PR” | Verify the PR URL and commit, then stop before review. |
| “Review this PR” | Start on the existing PR. A one-time review ends with findings. |

## How the coordinator runs tasks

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
- **Isolation.** Independent writers use [separate local branches and worktrees](create-pr/SKILL.md#before-editing) from the latest default branch on `origin`. Dependent or overlapping changes run sequentially on the integration checkout. Only the coordinator commits and pushes.
- **Recovery.** If a worker stalls, the coordinator [checks its status and changes](autonomous-orchestration/references/recovery.md) while unrelated work continues. If approved up front, an inactive worker or reviewer that cannot resume may be replaced once with the same permissions. On resume, the coordinator checks existing work and asks only for missing approvals.

### Which worker tools are used?

| Active host | Worker mechanism |
| --- | --- |
| [Orca](autonomous-orchestration/references/orca.md), including Codex or Claude inside Orca | Orca Workers and child worktrees for isolated edits |
| [Standalone Codex or Claude Code](autonomous-orchestration/references/native.md) | Native subagents |
| [Other hosts](autonomous-orchestration/references/new-host.md) | Reuse a verified adapter or ask before creating one. Approving a new adapter does not authorize dispatch. Solo execution also requires approval. |

## Which skills run when?

The coordinator loads only the skills needed for the task. You can also invoke each one directly.

| Skill | When it runs |
| --- | --- |
| [autonomous-workflow](autonomous-workflow/SKILL.md) | Set the endpoint and carry decisions across stages. |
| [autonomous-orchestration](autonomous-orchestration/SKILL.md) | Select the host, assign approved tasks and recover interrupted work. |
| [autonomous-discovery](autonomous-discovery/SKILL.md) | Choose a problem when the goal is open. |
| [datadog-root-cause-analysis](datadog-root-cause-analysis/SKILL.md) | Trace an incident with read-only Datadog evidence. |
| [autonomous-planning](autonomous-planning/SKILL.md) | Resolve unclear requirements and define testable tasks. |
| [hoplin-prd-writer](hoplin-prd-writer/SKILL.md) | Draft the PRD, check for duplicates and verify publication. |
| [github-issue-agent](github-issue-agent/SKILL.md) | Implement the selected issue or triage assigned issues when used separately. |
| [autonomous-optimize](autonomous-optimize/SKILL.md) | Compare performance and correctness on matched workloads. |
| [ux-improvement-workflow](ux-improvement-workflow/SKILL.md) | Review user journeys, agree on design choices and define success measures. |
| [create-pr](create-pr/SKILL.md) | Guard the checkout before edits, then publish verified changes. |
| [pr-review-loop](pr-review-loop/SKILL.md) | Run independent review and optionally [follow external feedback](pr-review-loop/references/external-review.md) in the active session. |
| [share-note-writer](share-note-writer/SKILL.md) | Write requested handoff notes from `spec.md` and completed work. |
