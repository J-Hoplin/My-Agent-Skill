# My Agent Skills

These twelve skills help you decide what to work on, investigate a problem, and carry a verified change through pull request review. Each skill name links to its instructions.

## Install with npx

With Node.js and npm installed, choose one of the following options. The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) reads the skills directly from this repository.

**Install the five autonomous skills and their delivery companions** for Codex and Claude Code across all projects. The workflow uses `create-pr` before repository edits and hands published PRs to `pr-review-loop`.

```sh
npx skills add J-Hoplin/My-Agent-Skill -g -a codex claude-code --skill 'autonomous-*' --skill hoplin-prd-writer --skill github-issue-agent --skill ux-improvement-workflow --skill create-pr --skill pr-review-loop -y
```

**Install all twelve skills** for both agents, including the UX, incident, and documentation skills.

```sh
npx skills add J-Hoplin/My-Agent-Skill -g -a codex claude-code --skill '*' -y
```

**Choose skills and agents interactively** from the project directory.

```sh
npx skills add J-Hoplin/My-Agent-Skill
```

To preview the catalog without installing, run `npx skills add J-Hoplin/My-Agent-Skill --list`. Omit `-g` to install in the current project. Omit `-y` to review the selections before installation.

### External UI/UX skills

Install these six external skills alongside `ux-improvement-workflow` for UI/UX work. The wildcard installation above covers only this repository. Agents should follow the [installation instructions](ux-improvement-workflow/references/install.md) and verify each skill and the separate [MCP connection](#external-mcp-servers) for each requested agent.

| External skill and upstream source | Role |
| --- | --- |
| [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-ux-pro-max) | Compare layout, type, color and visualization options against the user’s task. |
| [`design-system-starter`](https://github.com/softaworks/agent-toolkit/tree/main/skills/design-system-starter) | Define semantic tokens, reusable components and their states. |
| [`tailwind-design-system`](https://github.com/wshobson/agents/tree/main/plugins/frontend-mobile-development/skills/tailwind-design-system) | Map tokens to Tailwind v4 themes and responsive variants. |
| [`shadcn`](https://github.com/shadcn/ui/tree/main/skills/shadcn) | Choose existing primitives, variants and accessible compositions. |
| [`web-design-guidelines`](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) | Review the interface for keyboard, focus, form and responsive issues. |
| [`design-md`](https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-utilities/skills/design-md) | Record the approved system in the target project's `DESIGN.md` and check the result against it. |

UI/UX Pro Max also requires Python 3. For a fresh global install on Codex and Claude Code, run the following commands in order. Skip working installs and limit `-a` to the requested agents. For a project install, omit `-g` throughout.

```sh
npx skills add https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-ux-pro-max -g -a codex claude-code --skill ui-ux-pro-max -y
npx skills add https://github.com/softaworks/agent-toolkit/tree/main/skills/design-system-starter -g -a codex claude-code --skill design-system-starter -y
npx skills add https://github.com/wshobson/agents/tree/main/plugins/frontend-mobile-development/skills/tailwind-design-system -g -a codex claude-code --skill tailwind-design-system -y
npx skills add https://github.com/shadcn/ui/tree/main/skills/shadcn -g -a codex claude-code --skill shadcn -y
npx skills add https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines -g -a codex claude-code --skill web-design-guidelines -y
npx skills add google-labs-code/stitch-skills --skill design-md -g -a codex claude-code -y
```

### External MCP servers

#### [Screenrove](https://screenrove.com/agents) (`screenrove`)

For full harness or UI/UX setup, configure this server separately from `npx skills add`. Check each requested client in the target project. Reuse working connections and run only the missing registration for the requested scope. These commands register **user-wide** access. For project-only setup, follow the [scope and verification steps](ux-improvement-workflow/references/install.md#screenrove-mcp) instead.

| Client | Check first | Register if absent for this user | User OAuth if needed |
| --- | --- | --- | --- |
| Codex | `codex mcp get screenrove` | `codex mcp add screenrove --url https://screenrove.com/mcp` | Complete the browser prompt or run `codex mcp login screenrove` |
| Claude Code | `claude mcp get screenrove` | `claude mcp add --transport http --scope user screenrove https://screenrove.com/mcp --header "X-Screenrove-Sign-In: 1"` | In a new chat, open `/mcp`, select `screenrove` and sign in |

Restart the client session as needed. Verify `search_screens` and then `get_screen_image` on a public example per client. Report pending sign-in separately from a successful tool call. Never transfer credentials between clients.

### Recommended companion: pstack

We recommend installing [pstack](https://github.com/cursor/plugins/tree/main/pstack) alongside these skills for performance work. When available, `autonomous-optimize` uses its `benchmark-checklist` to check measurement quality and the Hillclimb playbook in `poteto-mode` to test one change at a time. The workflow also runs without pstack.

If you already use the pstack plugin, skip this step. Otherwise, install the pstack skills globally for Codex and Claude Code with a separate command.

```sh
npx skills add https://github.com/cursor/plugins/tree/main/pstack/skills -g -a codex claude-code --skill '*' -y
```

## Start with a goal

Use [autonomous-workflow](autonomous-workflow/SKILL.md) when a request spans several steps. It chooses the relevant skills and carries evidence, constraints, and verification criteria from one step to the next. For a single task, pick a skill from the tables below.

| Agent | Example |
| --- | --- |
| Codex | `$autonomous-workflow Find the biggest checkout issue and draft a task with acceptance criteria. Keep the investigation read-only.` |
| Claude Code | `/autonomous-workflow Find the main search bottleneck, fix it locally, and compare latency and result accuracy before and after.` |

## Agent workflow

Invoke `$autonomous-workflow` in Codex or `/autonomous-workflow` in Claude Code. For example, “Improve invoice exports. Show me the PRD and proposed team, then take the approved change through review.” The parent loads [autonomous-orchestration](autonomous-orchestration/SKILL.md) automatically. Each individual skill remains available separately.

```mermaid
flowchart TD
    W[autonomous-workflow] --> H[Resolve host and endpoint]
    H -->|Narrow request| N[Perform only the requested stage]
    H -->|Full delivery| D[Define problem and draft PRD]
    D --> A{Human approval of PRD, work and team}
    A -->|Revise| D
    A -->|Approved| P[Publish or reuse PRD]
    P --> B[Guard checkout and dispatch approved workers]
    B --> T[Integrate and verify]
    T -->|Failed checks| B
    T -->|Passed| PR[Push and verify PR]
    PR -->|PR only| Done[Report verified result]
    PR -->|Review approved| R[Independent review]
    R -->|No further work| Done
    R -->|Authorized fixes| T
```

### Task ownership

One worker owns a testable outcome across layers. For example, “Search devices” covers the query, API, UI and tests. “Export filtered devices” can proceed independently once both owners agree on filter semantics and the shared implementation is available. Give shared files a single writer. Use specialists only for distinct work.

Workers exchange focused questions and test evidence directly when the host supports peer messaging. Otherwise the coordinator relays them. The coordinator tracks agreements, resolves conflicts, verifies integration and opens one PR per PRD by default. The independent reviewer stays outside implementation.

For parallel writes, each independent task gets its own local branch and worktree from the verified origin default. The coordinator uses [the branch guard](create-pr/SKILL.md#before-editing) with `start "$TASK" --worktree "$NEW_PATH"` when the host does not provision one. Workers return changes for integration. Only the coordinator pushes the integrated branch.

Include one optional replacement per worker or reviewer in the initial plan. If approved, an inactive agent that cannot resume can be replaced once within the same assignment and permissions. Additional agents or expanded access still require approval.

After each result or wakeup, the coordinator verifies completed work and starts newly ready tasks. Dependent edits run sequentially on the integrated checkout. A blocked task does not stop unrelated work. After interruption, [reconcile workers, diffs and remote state](autonomous-orchestration/references/recovery.md) before resuming. The active host supplies wait and resume capabilities. No background service is installed.

### Host selection

The coordinator proposes workspaces, dependencies and permissions before dispatch. Inside Orca, use its installed `orchestration` skill for visible Workers and child worktrees when isolation is needed. Standalone Codex and Claude Code use native subagents. For other hosts, [discover or create an adapter](autonomous-orchestration/references/new-host.md). Preview the proposed skill and verify it before use. Skill creation and worker dispatch require separate authorization. Ask before creating a new adapter, expanding the team or switching to solo execution. Report any missing independent review. External reviewers, merging and deployment require separate authority.

Full delivery defaults to a Korean PRD in the current repository's GitHub Issues. Reuse matching issues and show the complete draft and operation before writing. A single confirmation can cover the exact PRD, assignments, conditional fixes, commit, push, PR and same-scope review fixes. By default the approved full run finishes after independent review without asking for GitHub reviewers. Explicit limits such as analysis only, local only or stop at PR creation take precedence.

### PRD preferences

Ask to use a different destination once, for this project or globally. For example, “Use Linear team OPS for PRDs in this project from now on.” A one-off request overrides the project file `my-agent-skills/prd.json` in the shared Git directory (or `.my-agent-skills/prd.json` outside Git), which overrides `~/.config/my-agent-skills/prd.json`. Without either, the default is `{"provider":"github-issue","target":"current"}`. The coordinator passes the resolved location to workers. See [settings and verification](hoplin-prd-writer/references/destination.md). Saving a preference never grants publication rights.

## Discovery, optimization, and planning

| Skill | What it does | Example request |
| --- | --- | --- |
| [autonomous-discovery](autonomous-discovery/SKILL.md) | Checks code, usage data, feedback, and open work for problems worth solving. Recommends a first priority, explains the evidence, and identifies what could change the decision. Read-only by default. | “Find the most costly source of friction on the dashboard over the last two weeks. Exclude work already underway.” |
| [autonomous-optimize](autonomous-optimize/SKILL.md) | Locates a bottleneck, measures a baseline, and tests one change at a time. Checks for incorrect results, regressions, and costs shifted to other parts of the system. | “Reduce CPU time per search without changing results or increasing errors. Make local changes and compare them with the baseline.” |
| [autonomous-planning](autonomous-planning/SKILL.md) | Compares customer requests with current behavior and existing work. Drafts a product brief and prioritized tasks, flags unresolved decisions, and leaves publication to the user unless requested. | “Turn recent export requests into a plan. Identify what should change now, what can wait, and which tickets already cover it.” |

Use any of the three on its own. If discovery identifies a measurable bottleneck, pass the findings to `autonomous-optimize`. If customers need different outcomes, use `autonomous-planning` to compare options and define the first deliverable.

These three skills work with the evidence available to the agent. External connectors are optional. The [measurement comparison script](autonomous-optimize/scripts/compare.py) requires Python 3.8 or later. The skills follow the permissions you grant and the rules of the target repository. They do not schedule recurring runs.

## Incident investigation and development

| Skill | What it does | Example request |
| --- | --- | --- |
| [datadog-root-cause-analysis](datadog-root-cause-analysis/SKILL.md) | Uses Datadog MCP in read-only mode to correlate logs, traces, metrics, and deployments. Separates the likely trigger from downstream symptoms and lists gaps in the evidence. | “Compare checkout API latency before and after yesterday’s deployment. Where did the slowdown start?” |
| [github-issue-agent](github-issue-agent/SKILL.md) | Triages GitHub issues assigned to you, groups duplicates, and checks whether each issue is actionable. Isolates approved work in separate Git worktrees and asks before pushing. | “Group my open issues by underlying bug and show me which ones you can reproduce.” |
| [create-pr](create-pr/SKILL.md) | Checks out a task branch from the latest default branch on `origin`, verifies the checkout before commits and pushes, and opens or updates a requested PR. | “Open a PR for the export timeout fix and include the verification results.” |
| [pr-review-loop](pr-review-loop/SKILL.md) | Runs an independent self-review, then optionally requests reviewers and follows up on feedback in the active session. | “Resume review of PR #42. Check the latest feedback, verify fixes, and explain each decision.” |

### Create PR

If you already installed only the autonomous skills, add the branch guard and review workflow together.

```sh
npx skills add J-Hoplin/My-Agent-Skill -g -a codex claude-code --skill create-pr --skill pr-review-loop -y
```

Use `$create-pr` in Codex or `/create-pr` in Claude Code. For a complete task, try `$autonomous-workflow Fix the invoice export timeout, verify the result, and open a PR.`

The [branch guard](create-pr/scripts/branch_guard.py) requires Python 3.8+, Git 2.25+, and access to `origin`. New branches follow `<git-nickname>/<task-title>`. With Git `user.name` set to `Alex`, the task “Fix export timeout” starts on `Alex/fix-export-timeout` at the freshly fetched default tip.

The workflow never commits directly to `main`, `master`, another shared branch, or detached HEAD. It checks the same task branch again before publishing. These checks run within the skills and do not install system-wide Git hooks.

The PR description connects the PRD or task brief to user-visible behavior, decisions, alternatives, scope, and verification results. It distinguishes approved requirements from proposals and keeps the repository's template.

### Review a pull request

After publication, a separate read-only agent reviews the current commit against the requirements. The author verifies findings, fixes supported issues within scope, and requests a fresh check after pushing. This self-review does not submit a GitHub approval.

```mermaid
flowchart TD
    PR["Published PR"] --> Self["Independent self-review"]
    Self -->|Actionable finding| Fix["Fix, verify and push"]
    Fix --> Self
    Self -->|Ready| Choice{"Request reviewers?"}
    Choice -->|No| Finish(["Finish"])
    Choice -->|Yes| Ask["Request selected reviewers"]
    Ask --> Read["Read the current PR and feedback"]
    Read -->|Feedback| Decide["Evaluate each comment"]
    Decide -->|Valid| Patch["Verify fix, push and recheck"]
    Decide -->|Disagree or already fixed| Reply["Reply with evidence"]
    Patch --> Reply
    Reply --> Resolve["Resolve addressed review threads"]
    Resolve --> Read
    Decide -->|Needs a decision| Pause(["Leave open and ask"])
    Read -->|Waiting for review| Wait["Wait 15 minutes in session"]
    Wait --> Read
    Read -->|Done or closed| Finish
```

Choose **no reviewers** to finish after self-review. With review follow-up enabled, the agent checks immediately and then every 15 minutes by default while the session stays active. If review is still pending after 24 hours, it pauses and reports what remains. You can specify a different interval or deadline.

**The agent decides when another check would help.** A bot can leave comments without approving. Once the agent has addressed those comments and verified that no further run or response is expected, it stops and reports any remaining merge requirements separately. An approval does not end monitoring while new feedback still needs work.

The workflow uses GitHub's existing history, review threads and commits. It creates no background jobs or state files and never merges a PR. Fixes require a verified checkout of the original task branch. The agent leaves disputed or blocked work open until it can address the outstanding concern.

To resume an existing review, use `$pr-review-loop` in Codex or `/pr-review-loop` in Claude Code with the PR URL. Specify any limits, such as “Review once and report only” or “Follow the requested reviewers, fix and push verified changes, reply to comments, and resolve addressed threads.”

### Analyze with Datadog

Codex displays this skill as **Analyze with Datadog**. Use `datadog-root-cause-analysis` to install or invoke it. If you installed all skills, skip this command.

```sh
npx skills add J-Hoplin/My-Agent-Skill -g -a codex claude-code --skill datadog-root-cause-analysis -y
```

Connect Datadog MCP with read access in the agent you use. Include the service, environment, region, and incident window with its time zone so the agent can compare the same population across signals.

| Agent | Example |
| --- | --- |
| Codex | `$datadog-root-cause-analysis Investigate checkout-api 502s in prod, us-east-1, from 09:00 to 09:30 UTC on 2026-12-10. Compare with the previous 30 minutes.` |
| Claude Code | `/datadog-root-cause-analysis Trace the checkout-api latency spike in prod, us-east-1, from 09:00 to 09:30 UTC on 2026-12-10. Which dependency delayed requests?` |

The investigation is read-only. The [report](datadog-root-cause-analysis/references/report-contract.md) separates confirmed facts from hypotheses and proposes checks to verify a fix.

## UX and interface design

| Skill | What it does | Example request |
| --- | --- | --- |
| [ux-improvement-workflow](ux-improvement-workflow/SKILL.md) | Reviews an available screen immediately, even without a reported problem. Compares user groups, agrees on a direction with you, and defines how to measure the change after release. Creates mockups on request. | “Operators keep going back to the list to change filters. Find where they lose time and how we could measure an improvement.” |

Use all six [external skills](#external-uiux-skills) by default. Every UI/UX result explicitly answers [four questions](ux-improvement-workflow/SKILL.md#four-questions-for-every-uiux-result), even for research or a recommendation to keep the screen unchanged.

1. Who uses the product, for what purpose, and what counts as completion?
2. What decision do they make, and why show information always, conditionally, in details or leave it out?
3. Which design system, tokens, components and patterns express those cues, and why?
4. How can users spot and compare them across states and devices, and how will we check accessibility and visibility?

Keep short reviews brief. Separate evidence, assumptions, unknowns and decisions needing approval. For design work, UI and UX designers cross-check the answers and explain how they resolved conflicts. A solo agent labels both perspectives without claiming independent agreement. Only for a requested mockup, hand off the approved system, build and recheck the same four answers.

For design work, read the applicable `DESIGN.md` first. Before choosing a direction, search Screenrove with generic public terms and inspect selected images. Link to each source and explain which patterns you adopt or reject for the user’s task. If access is unavailable, identify the gap and alternate evidence. Record approved decisions with `design-md` when project edits are in scope. Use project code, tokens and approved materials when Stitch is unavailable. Installation, reviews and research leave design files untouched.

## Product requirements and team updates

| Skill | What it does | Example request |
| --- | --- | --- |
| [hoplin-prd-writer](hoplin-prd-writer/SKILL.md) | Drafts a Korean PRD for a current-repository GitHub issue or configured destination. Confirms the full draft before publication. | “Draft a PRD for changing a reservation based on the discussion in this ClickUp ticket.” |
| [share-note-writer](share-note-writer/SKILL.md) | Uses the task’s `spec.md` and completed work to write the notes each audience needs. Saves frontend, backend, or team updates in `sharenotes/` beside the spec. | “Use this task’s spec.md to write a frontend integration note and a short team update.” |
