# My Agent Skills

Give [autonomous-workflow](autonomous-workflow/SKILL.md) a goal. The agent you talk to becomes the **coordinator**. It investigates the problem, proposes a plan for your approval, then manages the work through one verified pull request and independent review.

## Quick start

Install or update all 12 repository skills for Codex and Claude Code with Node.js and npm. Omit `-g` for a project-only install.

```sh
npx skills add J-Hoplin/My-Agent-Skill -g -a codex claude-code --skill '*' -y
```

| Client | Try this |
| --- | --- |
| Codex | `$autonomous-workflow Let operators search devices and export the filtered list.` |
| Claude Code | `/autonomous-workflow Let operators search devices and export the filtered list.` |

For a narrower task, add **“investigate only,” “keep changes local,”** or **“stop after opening the PR.”**

Repository edits require Git 2.25+, Python 3.8+ and access to `origin`. For UI/UX work, [set up the six external skills and Screenrove MCP](ux-improvement-workflow/references/install.md) separately.

## How the coordinator works

The coordinator loads [autonomous-orchestration](autonomous-orchestration/SKILL.md) automatically. It chooses the host’s worker tools and shows you the full product requirements document (PRD), task owners, dependencies, checks and requested permissions before dispatch.

```mermaid
flowchart TD
    Plan["Coordinator drafts<br/>the PRD and task plan"] --> Approval{"Approve?"}
    Approval -->|Revise| Plan
    Approval -->|Yes| C["Publish or reuse the PRD<br/>and assign ready tasks"]
    C --> A["A · Device search<br/>Branch A + worktree A"]
    C --> B["B · Filtered export<br/>Branch B + worktree B"]
    A --> Verify["Coordinator integrates<br/>and tests both changes"]
    B --> Verify
    Verify -->|Pass| PR["Open or update one PR"]
    Verify -->|Fail| Fix["Task owner fixes the issue"]
    Fix --> Verify
    PR -->|Full workflow| Review["Independent review"]
    Review -->|Approved fixes| Fix
    Review -->|Complete| Report["Report results"]
    PR -->|PR only| Report
    classDef coordinator fill:#e6f0ff,stroke:#3973bb,color:#102d52
    classDef worker fill:#e4f5ee,stroke:#24755d,color:#124637
    class Plan,C,Verify,PR,Report coordinator
    class A,B,Fix worker
```

The coordinator defaults to a Korean PRD in a new or matching GitHub issue in the current repository. You can [change the destination](hoplin-prd-writer/references/destination.md) for one task, a project or all projects. Approval covers only the actions you agreed to. External reviewer requests, merging and deployment require separate permission.

## How tasks work together

Each worker owns a task across the UI, API and tests. In this example, search and export can start in parallel because they use an existing filter format and edit separate files.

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
    Note over C,B: Coordinator compares exported IDs with search results
    opt Export omits matching devices
        C->>B: Reproduce the mismatch and fix the export
        B-->>C: Revised patch and regression test
        Note over C,B: Coordinator integrates the fix and reruns checks
    end
```

- **Communication.** Workers consult affected peers directly when supported. Otherwise the coordinator relays the question and answer.
- **Isolation.** Independent writers use [separate local branches and worktrees](create-pr/SKILL.md#before-editing) from the latest default branch on `origin`. Dependent or overlapping changes run sequentially on the integration checkout. Only the coordinator commits and pushes.
- **Recovery.** If a worker stalls, the coordinator [checks its status and changes](autonomous-orchestration/references/recovery.md) while unrelated work continues. If approved up front, an inactive worker or reviewer that cannot resume may be replaced once with the same permissions.

### Which worker tools are used?

| Active host | Worker mechanism |
| --- | --- |
| [Orca](autonomous-orchestration/references/orca.md), including Codex or Claude inside Orca | Orca Workers and child worktrees for isolated edits |
| [Standalone Codex or Claude Code](autonomous-orchestration/references/native.md) | Native subagents |
| [Other hosts](autonomous-orchestration/references/new-host.md) | Reuse a verified adapter or ask before creating one. Solo execution also requires approval. |

## Individual skills

Use any skill directly for a single stage.

| Stage | Skills |
| --- | --- |
| Coordinate | [Workflow](autonomous-workflow/SKILL.md) · [Orchestration](autonomous-orchestration/SKILL.md) |
| Investigate | [Discovery](autonomous-discovery/SKILL.md) · [Datadog root cause analysis](datadog-root-cause-analysis/SKILL.md) |
| Plan | [Planning](autonomous-planning/SKILL.md) · [PRD writer](hoplin-prd-writer/SKILL.md) |
| Implement | [GitHub issues](github-issue-agent/SKILL.md) · [Performance](autonomous-optimize/SKILL.md) · [UI/UX](ux-improvement-workflow/SKILL.md) |
| Deliver | [Create PR](create-pr/SKILL.md) · [Review loop](pr-review-loop/SKILL.md) · [Share notes](share-note-writer/SKILL.md) |
