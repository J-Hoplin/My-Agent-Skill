## Stage 5. Metric definition

After agreeing on a change, define how to measure the completion condition from question 1 and check for regressions such as wrong decisions or failed recovery. Fewer clicks alone cannot prove improvement.

Write six things for each metric.

| Field | Content |
|---|---|
| Name | The metric's name |
| Pain point it answers | If this cannot be filled in, drop the metric |
| Formula | What is divided by what |
| Data source | RUM query, log query, and so on, written so stage 9 can rerun it unchanged |
| Current value | The value measured at stage 2, or "no baseline" |
| When to measure | How many days after release to measure again |

- With two or more groups, measure per group and add one metric that checks whether fixing one group made another worse.
- A value that is not collected today goes into an instrumentation plan. For each event give the name, description, where it fires (screen and action), and properties.
- A multi-step task gets separately named start and finish events. One event with a step number cannot be read step by step.
- Do not add collection for every button click, hover, or keystroke, or anything added "just in case". Data nobody uses hides the signal.
- Keep free-text input, full URLs with query strings, and emails out of event properties.
- When a metric has "no baseline", recommend starting collection before release. Otherwise there is nothing to compare against afterwards.

Show the metric table and get the user's confirmation.

## Stage 6. Mockup check

Skip stage 7 unless explicitly requested. Honor an existing request once the direction, design system and applicable metrics are agreed. Clarify only unresolved scope before building.

## Stage 7. Mockup (optional)

After stage 4 review and approval, hand the approved `DESIGN.md` or in-context brief to the mockup designer within the authorized team. Include the task and decision, visibility rules, tokens, components, patterns, states, constraints and pass conditions. A single agent carries the same brief forward in context.

Before building, check the following in available project code or design references. Flag missing evidence and use only agreed choices.

- Design system: color, type size, spacing, and radius values
- Components to be used: the real markup and classes of buttons, tables, tabs, inputs, badges, and so on
- For a specific-page improvement: every component and every piece of copy on that page

Rules:

- Reuse the existing design system by default. If the user approved a redesign, follow the agreed tokens, components and patterns. Get agreement for departures outside that scope.
- For a specific-page improvement, keep the page's current structure and change it from there.
- Reuse existing copy where it fits. Keep necessary labels, status and recovery instructions. Match the agreed tone and avoid unrelated explanatory copy.
- Add no information block that was not asked for.
- For interactive mockups, provide a way to switch between example cases. Respect a static scope. Label example data as example data.
- After building, recheck the mockup against all four answers and the agreed system. Walk through relevant success and failure cases. Correct in-scope mismatches and recheck. Report reuse, departures, actual results and untested behavior. Return changes to agreed decisions for approval.

## Stage 8. Documentation (optional)

Write a PRD when the user asks. Use a PRD-writing skill when one is available. Show the whole draft and publish exactly what was approved. Any edit needs approval again.

## Stage 9. Post-release measurement

Measure the stage 5 metrics again from the same source with the same formula. Give before, after, and difference for each metric in a table, split by group. For a metric that got worse, list candidate causes with evidence. Say so when the sample is small.
