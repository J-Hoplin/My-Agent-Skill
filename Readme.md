# My Agent Skills

These ten skills help you decide what to work on, investigate a problem, or turn a decision into a change the team can verify. Each skill name links to its instructions.

## Install with npx

With Node.js and npm installed, choose one of the following options. The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) reads the skills directly from this repository.

**Install the four autonomous skills** for Codex and Claude Code across all projects. This includes the workflow, discovery, planning, and optimization.

```sh
npx skills add J-Hoplin/My-Agent-Skill -g -a codex claude-code --skill 'autonomous-*' -y
```

**Install all ten skills** for both agents, including the UX, incident, and documentation skills.

```sh
npx skills add J-Hoplin/My-Agent-Skill -g -a codex claude-code --skill '*' -y
```

**Choose skills and agents interactively** from the project directory.

```sh
npx skills add J-Hoplin/My-Agent-Skill
```

To preview the catalog without installing, run `npx skills add J-Hoplin/My-Agent-Skill --list`. Omit `-g` to install in the current project. Omit `-y` to review the selections before installation.

## Start with a goal

Use [autonomous-workflow](autonomous-workflow/SKILL.md) when a request spans several steps. It chooses the relevant skills and carries evidence, constraints, and verification criteria from one step to the next. For a single task, pick a skill from the tables below.

| Agent | Example |
| --- | --- |
| Codex | `$autonomous-workflow Find the biggest checkout issue and draft a task with acceptance criteria. Keep the investigation read-only.` |
| Claude Code | `/autonomous-workflow Find the main search bottleneck, fix it locally, and compare latency and result accuracy before and after.` |

## Agent workflow

Start with discovery for an open goal, or go directly to the relevant skill for a known target. Solid arrows show the main routes. Dashed arrows show optional follow-ups that depend on your request and the evidence.

```mermaid
flowchart TD
    W(["autonomous-workflow"]) -->|Open goal| D["autonomous-discovery<br/>Rank problems by impact"]
    W -->|Known target| R{"What needs attention?"}
    D --> R

    R -->|Incident| I["datadog-root-cause-analysis"]
    R -->|Performance| O["autonomous-optimize"]
    R -->|Product| P["autonomous-planning"]
    R -->|Usability| U["ux-improvement-workflow"]

    I -.->|Confirmed bottleneck| O
    P -.->|Korean PRD| A["hoplin-prd-writer"]
    U -.->|Visual design| V["ui-ux-pro-max"]
    P -.->|Assigned issue| G["github-issue-agent"]
    G --> T["Verify the change"]
    O --> T
    T -.->|Try another hypothesis| O
    T -.->|Requested handoff| S["share-note-writer"]
```

The workflow stops at the outcome you request. A task draft ends at planning. A local performance fix includes a baseline, a change, and a comparison of speed and correctness. If a companion skill is missing, the workflow continues with the guidance and evidence available.

Investigations stay read-only. If you leave the outcome open, the workflow proposes one next step in chat. Publishing, merging, and deployment each require permission.

## Discovery, optimization, and planning

| Skill | What it does | Example request |
| --- | --- | --- |
| [autonomous-discovery](autonomous-discovery/SKILL.md) | Checks code, usage data, feedback, and open work for problems worth solving. Recommends a first priority, explains the evidence, and identifies what could change the decision. Read-only by default. | “Find the most costly source of friction on the dashboard over the last two weeks. Exclude work already underway.” |
| [autonomous-optimize](autonomous-optimize/SKILL.md) | Locates a bottleneck, measures a baseline, and tests one change at a time. Checks for incorrect results, regressions, and costs shifted to other parts of the system. | “Reduce CPU time per search without changing results or increasing errors. Make local changes and compare them with the baseline.” |
| [autonomous-planning](autonomous-planning/SKILL.md) | Compares customer requests with current behavior and existing work. Drafts a product brief and prioritized tasks, flags unresolved decisions, and leaves publication to the user unless requested. | “Turn recent export requests into a plan. Identify what should change now, what can wait, and which tickets already cover it.” |

Use any of the three on its own. If discovery identifies a measurable bottleneck, pass the findings to `autonomous-optimize`. If customers need different outcomes, use `autonomous-planning` to compare options and define the first deliverable.

These three skills work with the evidence available to the agent. External connectors and pstack are optional. The [measurement comparison script](autonomous-optimize/scripts/compare.py) requires Python 3.8 or later. The skills follow the permissions you grant and the rules of the target repository. They do not schedule recurring runs.

## Incident investigation and development

| Skill | What it does | Example request |
| --- | --- | --- |
| [datadog-root-cause-analysis](datadog-root-cause-analysis/SKILL.md) | Uses Datadog MCP in read-only mode to correlate logs, traces, metrics, and deployments. Separates the likely trigger from downstream symptoms and lists gaps in the evidence. | “Compare checkout API latency before and after yesterday’s deployment. Where did the slowdown start?” |
| [github-issue-agent](github-issue-agent/SKILL.md) | Triages GitHub issues assigned to you, groups duplicates, and checks whether each issue is actionable. Isolates approved work in separate Git worktrees and asks before pushing. | “Group my open issues by underlying bug and show me which ones you can reproduce.” |

### Analyze with Datadog

Codex displays this skill as **Analyze with Datadog**. Use `datadog-root-cause-analysis` to install or invoke it. If you installed all ten skills, skip this command.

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
| [ux-improvement-workflow](ux-improvement-workflow/SKILL.md) | Checks conversations, usage data, and code to investigate a usability problem you describe. Compares user groups, agrees on a direction with you, and defines how to measure the change after release. Creates mockups on request. | “Operators keep going back to the list to change filters. Find where they lose time and how we could measure an improvement.” |
| [ui-ux-pro-max](ui-ux-pro-max/SKILL.md) | Designs or reviews web and mobile interfaces for layout, color, typography, accessibility, and responsive behavior. | “Review the mobile order table. Long product names overlap the status labels on narrow screens.” |

The design search in `ui-ux-pro-max` requires the original distribution’s `scripts/` and `data/` directories. The two files in this repository contain only their paths.

## Product requirements and team updates

| Skill | What it does | Example request |
| --- | --- | --- |
| [hoplin-prd-writer](hoplin-prd-writer/SKILL.md) | Reads a specific ClickUp ticket and drafts a Korean product requirements document (PRD) from the user’s perspective. Shows the full draft for approval before updating the ticket. | “Draft a PRD for changing a reservation based on the discussion in this ClickUp ticket.” |
| [share-note-writer](share-note-writer/SKILL.md) | Uses the task’s `spec.md` and completed work to write the notes each audience needs. Saves frontend, backend, or team updates in `sharenotes/` beside the spec. | “Use this task’s spec.md to write a frontend integration note and a short team update.” |
