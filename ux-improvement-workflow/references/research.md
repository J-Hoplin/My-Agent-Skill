## Stage 1. Evidence gathering

### Tools

Use MCP tools first and a CLI when there is none. When a tool ships its own guidance (skill guides, usage notes), read that first.

| Evidence | Question it answers | First choice | Second choice |
|---|---|---|---|
| Slack conversations | What people find inconvenient, and what they check in what order when something breaks | Slack MCP | None |
| RUM | How people actually move through the product | Datadog MCP | Datadog CLI |
| Logs | What failed, and who changed what | Datadog MCP | Datadog CLI |
| Code | How the screen is built today: step count, features present and absent | Local repository and git | gh CLI |

Start with supplied material. Use only relevant, authorized sources. For a live screen check, use a browser within scope.

After the conclusion, name the evidence used, relevant gaps and, for measurements, the period and sample size.

### Order of analysis

1. **Choose lenses.** Read the user's situation and pain points and pick the lenses that apply from "Analysis lenses" below. Refer to a lens by its name in replies; the numbers in the table are for this document only. Use a lens that is not on the list when the situation calls for it. State the chosen lenses and the reason in one or two lines before analyzing, so the user can redirect at once.
2. **Prepare.** Identify the RUM application and the attributes available. Exclude QA accounts, test accounts, and automated sessions. If groups cannot be identified, mark that comparison unverified.
3. **Background.** Look briefly at usage, entry, and navigation paths.
4. **Chosen lenses.** Look at these in depth.
5. **Narrow.** For each lens go from all users, to each group, to representative users.
6. **Widen once.** When a value looks odd, widen to one adjacent lens. For example, many round trips lead to session replay to find the reason.
7. **Cross-check.** Put what people said in Slack beside what they did in RUM. When they differ, record both and ask only if the discrepancy blocks a decision.

### Analysis lenses

This is a list of what can be looked at. Do not run all of it.

| # | Lens | Question it answers | How to look |
|---|---|---|---|
| 1 | Usage | Which screens are used, and how much | Visits, users, and time spent per screen |
| 2 | Entry | Where sessions start | Distribution of first screens, share that passes through home |
| 3 | Navigation path | How people reach their destination | Screen-to-screen transitions, screens visited before the target |
| 4 | Round trips | Where people go back and forth | Repeated moves between two screens in one session |
| 5 | Abandonment | Where people stop | Last screen of the session, tasks started and not finished |
| 6 | Task time | How long one job takes | Time and clicks from the start action to the finish action |
| 7 | Finding | Whether people find what they want | Search usage rate, move after search, repeat searches, empty results, filter use. Do not read raw search terms |
| 8 | Feature use | What is used and what is not | Clicks per button, tab, and filter |
| 9 | Frustration signals | Where people get stuck | Repeated clicks, clicks on unresponsive areas, errors right after a click |
| 10 | Errors | What fails | Errors per screen and action, behavior after the error |
| 11 | Speed | Where it is slow | Screens over 2.5 s load, 200 ms click response, or 0.1 layout shift |
| 12 | Input | What happens while entering data | Failed submits, leaving before save, repeated edits to the same value |
| 13 | Environment | Conditions of use | Device, screen size, browser |
| 14 | Repeated patterns | Whether a task is done in the same order every time | Repeated paths of the same user, time of day |
| 15 | Session replay | Why the numbers look the way they do | Replays of a few representative sessions |

Examples of choosing:

- "Settings are hard to find" → 7 Finding, 4 Round trips, 9 Frustration signals
- "Saving is slow" → 11 Speed, 10 Errors, 5 Abandonment
- "There are so many alerts that people ignore them" → 8 Feature use (are alerts clicked), 5 Abandonment (do people leave the alert screen at once)

### When there is no RUM

Answer the questions RUM would have answered from other evidence, and mark what cannot be answered as "not verified".

| Question RUM would answer | Substitute evidence | Level |
|---|---|---|
| Which screens are used, and how much | API call counts in server logs, another analytics tool | Substitutable |
| Where sessions start and how people move | Server logs joined by user and time | Rough only |
| What fails and where it is slow | Server logs and APM | Server side only |
| Who changed what | Audit log, change history | Substitutable |
| How many steps there are | Follow the screen flow in code and count | Substitutable |
| The order people actually work in | Slack conversations, asking the user | Stated only |
| Where people get stuck and why | Ask a few users for a screen share or recording | On request |
| Repeated clicks, dead clicks, layout shift | None | Not verified |

Without behavioral data, use known task descriptions and available code. Ask for a walkthrough only if necessary to settle a material question.

### Rules for analysis

- A UX finding about the same screens that falls outside the user's situation stays out of scope and is reported separately as "also found", one line each. This keeps the scope from growing unnoticed. Leave out anything that is not about the product's UX, such as test failures, security matters, or unrelated requests.
- When a needed value is not collected, write "instrumentation needed" and carry it to stage 5.
- When quoting Slack or any other conversation, name the person who said it and give the date and channel. The user needs to know whom to go back to.
- In RUM and log data, refer to users by identifier. Emails and raw search terms do not appear in results.
- RUM shows what people did. Why they did it comes from Slack conversations and session replay.

## Stage 2. Sharpening

- **Define the groups.** Split by how people work, not by job title. Define each group in one line of the form "a person who ...". With several groups, the definitions should contrast.
- **Group comparison table.** Compare every group on the same axes (template below).
- **Separate the stated complaint from its cause.** What someone said is a symptom. Write as a cause only what was confirmed on the screen or in the records.
- **Baseline.** When a group uses another tool or an older way to do the same job, count the steps for both side by side. Use this comparison alongside completion and error rates in stage 4.
- **Current values.** Measure today's value for each number tied to a pain point. These become the baselines for the stage 5 metrics.
- **Settle the number of groups.** If one group was assumed and the usage records split clearly into two patterns, ask the user whether to split the group.

Keep the stage 2 reply short enough to read in about two minutes:

- One or two lead sentences, then in this order: evidence used, the group comparison table, the sharpened problem list, the questions to confirm.
- Report only the numbers that bear on a pain point, six at most. Say that more is available and give it when asked.
- One table for the groups and at most one table for numbers. Do not add per-account or per-screen breakdown tables unless the user asks.
- At most three confirmation questions, the ones that change what happens next.

Show the result and get the user's confirmation before proceeding to design.

## Stage 3a. Contact points and conflicts (two or more groups)

1. Write each group's typical task from start to finish and overlay them. A contact point is a screen both pass through, or a place where work is handed from one group to another.
2. Screens that are contact points are the center of the improvement. A screen only one group uses stays designed for that group.
3. Sort needs into shared and conflicting.
   - Shared: both sides want it for the same reason. It becomes a requirement as is.
   - Conflicting: the two sides want opposite things from the same screen. Put both positions on one row.
   - Needs that look alike and have different reasons are not merged into shared.
4. Rate the severity of each conflict.

| Severity | Criterion |
|---|---|
| High | The direct reason one group stops using the product |
| Medium | Inconvenient and still usable |
| Low | A difference of taste or habit |

## Stage 3b. Prioritization (one group)

Skip conflict sorting. Rank the pain points by frequency (how often people hit it) and severity (how badly it blocks them), with evidence for each rank.

## Output templates

**Group comparison table**

| Axis | Group A | Group B |
|---|---|---|
| One-line definition | | |
| Main work | | |
| Screens they stay on | | |
| How often they come to this feature | | |
| How much they change at once | | |
| Tools used alongside | | |
| Complaint in their own words (quote) | | |
| Cause of the complaint (confirmed) | | |

**Conflict table**

| Conflict | Group A position | Group B position | Severity | Principle applied |
|---|---|---|---|---|

**Decisions needed**

| To decide | Options | Recommendation | Reason | Who decides |
|---|---|---|---|---|
