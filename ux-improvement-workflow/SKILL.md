---
name: "ux-improvement-workflow"
description: "Use by default for UI/UX improvements, visual design and interface reviews of existing screens or features. Sharpens the situation and pain points the user defines with evidence from Slack, Datadog RUM, logs and code, maps where user groups' needs overlap and conflict, agrees on a direction, defines metrics that show whether the change worked, and builds a mockup only on request with the agreed design system. Use whenever the conversation turns to UX or usability improvement, a screen that is hard or annoying to use, usage-pattern or RUM analysis, measuring the effect of a UX change, or reworking the UI/UX of a specific page, even if the user never names the skill. Match equivalent requests in Korean."
---

# UX Improvement Workflow

A procedure that starts from the situation and pain points the user gives, sharpens them with evidence, settles the direction through discussion, and leaves behind metrics that show whether the change worked. It works for one user group or several.

The "Writing rules" section at the end applies to every output at every stage: chat replies, tables, copy inside mockups, PRDs. When another instruction conflicts with the writing rules, follow the writing rules.

## Default UI/UX skills

For every UI/UX improvement, design or review, load all five external skills by name and read their installed `SKILL.md` files. The user does not need to name them. Use the [setup guide](references/install.md) if any are missing. Installation requires an installation request. Otherwise report the gap and continue with supported work.

1. Use `ui-ux-pro-max` to compare approaches against the product purpose, user groups, decisions and information hierarchy. Distinguish observed problems from design suggestions.
2. Use `design-system-starter` to map that hierarchy to tokens, component states and repeatable patterns. Check how people distinguish, scan and compare the information.
3. Use `tailwind-design-system` for theme and responsive rules and `shadcn` for component composition and variants. Adapt their principles to the project stack. Keep existing dependencies unless a change is requested.
4. Use `web-design-guidelines` to check interaction, accessibility and responsive behavior. Distinguish design checks from browser verification.

Apply these within the stages below. Preserve the requested scope, approval steps and project constraints. A review alone does not authorize a mockup or code changes.

## Working principles

- **The user defines the problem.** Never invent the situation or the pain points. Analysis built on an invented problem has to be redone.
- **Say when there is no evidence.** Do not fill gaps with guesses. Label each finding as measured, estimated from logs, or stated by a person.
- **Do not ask the user what code or records can answer.** Ask about situation, policy, and priority.
- **Agree on direction in words first.** A screen drawn before agreement has no visible purpose.
- **Stop and wait at the stages where the user answers.** Those are stages 0, 2, 4, 5, and 6.
- **When a choice is needed, give the options, a recommendation, and the reason.** Separate what can be decided now from what someone else has to confirm.
- **Lead with the conclusion.** Keep evidence short and add more when asked.
- **Report the core, and give detail only when the user asks.** Each reply carries the conclusion, the few facts that support it, and the question the user has to answer. A long reply buries that question. Leave out breakdowns, implementation detail (component names, API fields, file paths), and secondary findings, and say in one line that they are available. When the user asks for more, give it in full.
- **Check what a screen shows before saying it.** A statement that a screen has or lacks something is written only after reading the component that renders that screen, or looking at the screen itself. A leftover type, label key, or unused query in the code does not show that something is on screen. When neither the code nor the screen can be reached, ask the user to connect the repository or the app, or to send a screenshot, and name the statement that is waiting on it. Do not write such a statement as a guess.
- **Reply in the user's language.**
- For Korean replies, read the [Korean output vocabulary](assets/ko-vocabulary.md) and use its preferred terms, word lists, and examples consistently.

Skip stages the conversation has already completed. If the user comes back after release asking whether things improved, go straight to stage 9.

## Stages at a glance

| Stage | What happens | Output | Exit condition |
|---|---|---|---|
| 0. Input check | Receive the situation and pain points | Input summary | Situation and pain points are both present |
| 1. Evidence gathering | Collect evidence from Slack, RUM, logs, and code | Evidence list with sources | Each pain point has evidence or is marked "no evidence" |
| 2. Sharpening | Pin down the pain points, per-group usage patterns, and current values | Group comparison table, sharpened problem list, current values | The user confirms it is right |
| 3a. Contact points and conflicts | When there are two or more groups | Contact-point list, conflict table | Each conflict has both positions and a severity |
| 3b. Prioritization | When there is one group | Priority list | Each rank has evidence |
| 4. Principles and direction | Write principles and turn them into screen changes | Principles, what changes, scenarios, decisions needed, concerns | The user agrees with the direction |
| 5. Metric definition | Define the metrics that show whether it improved | Metric table, instrumentation plan | Each pain point has at least one metric |
| 6. Mockup check | Ask whether to build one | None | The user says to build it |
| 7. Mockup (optional) | Build with the agreed design system | Mockup | Passes the mockup rules |
| 8. Documentation (optional) | Write a PRD when asked | PRD draft | Approved exactly as drafted |
| 9. Post-release measurement | Measure again the same way after release | Before/after comparison | Each metric has a before and an after value |

When the user says something is wrong at stage 2 or 4, go back to that stage's analysis instead of adjusting the screen or the wording. First work out whether the objection is about appearance or about direction.

## Stage 0. Input check

Two inputs are required.

- **Situation**: what the user is trying to solve right now
- **Pain points**: who is inconvenienced by what

If either is missing, ask for that one thing and stop. Goal, target user groups, scope (whole product or a specific page), and KPIs are welcome when given; when they are not, fill them in at stages 2 and 5.

Fix the target user groups here. A group that does not use this product is not brought in at any later stage.

Summarize what was received in three or four lines, then move to stage 1.

## Stage 1. Evidence gathering

### Tools

Use MCP tools first and a CLI when there is none. When a tool ships its own guidance (skill guides, usage notes), read that first.

| Evidence | Question it answers | First choice | Second choice |
|---|---|---|---|
| Slack conversations | What people find inconvenient, and what they check in what order when something breaks | Slack MCP | None |
| RUM | How people actually move through the product | Datadog MCP | Datadog CLI |
| Logs | What failed, and who changed what | Datadog MCP | Datadog CLI |
| Code | How the screen is built today: step count, features present and absent | Local repository and git | gh CLI |

Scrape screens through a browser or ask the user to paste material only when neither MCP nor CLI is available. The exception is checking what a screen shows: when the code cannot be read, look at the screen through a browser tool, and when that is not possible either, ask the user for access or a screenshot.

At the start, check which evidence sources are reachable. Put "evidence used this time", the period, and the sample size at the top of the result. For a source that is not connected, say the work proceeds without it.

### Order of analysis

1. **Choose lenses.** Read the user's situation and pain points and pick the lenses that apply from "Analysis lenses" below. Refer to a lens by its name in replies; the numbers in the table are for this document only. Use a lens that is not on the list when the situation calls for it. State the chosen lenses and the reason in one or two lines before analyzing, so the user can redirect at once.
2. **Prepare.** Identify the RUM application and the attributes available. Exclude QA accounts, test accounts, and automated sessions. If no attribute ties a user to a group, ask for a roster.
3. **Background.** Look briefly at usage, entry, and navigation paths.
4. **Chosen lenses.** Look at these in depth.
5. **Narrow.** For each lens go from all users, to each group, to representative users.
6. **Widen once.** When a value looks odd, widen to one adjacent lens. For example, many round trips lead to session replay to find the reason.
7. **Cross-check.** Put what people said in Slack beside what they did in RUM. When they differ, record both and ask the user.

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

When there is no behavioral data at all, have the user describe each group's typical task from start to finish and check it against the step count from code.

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
- **Baseline.** When a group uses another tool or an older way to do the same job, count the steps for both side by side. This number is the pass line for the stage 4 scenarios.
- **Current values.** Measure today's value for each number tied to a pain point. These become the baselines for the stage 5 metrics.
- **Settle the number of groups.** If one group was assumed and the usage records split clearly into two patterns, ask the user whether to split the group.

Keep the stage 2 reply short enough to read in about two minutes:

- One or two lead sentences, then in this order: evidence used, the group comparison table, the sharpened problem list, the questions to confirm.
- Report only the numbers that bear on a pain point, six at most. Say that more is available and give it when asked.
- One table for the groups and at most one table for numbers. Do not add per-account or per-screen breakdown tables unless the user asks.
- At most three confirmation questions, the ones that change what happens next.

Show the result and get the user's confirmation.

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

## Stage 4. Principles and direction

### Principles

For each conflict or pain point, write one sentence stating what to follow. If a proposed screen cannot be judged against the principle with a yes or no, rewrite the principle.

Before picking a side in a conflict, look for an arrangement in which neither side gains a step.

| Kind of conflict | How to resolve it |
|---|---|
| Screen layout | Fit the screen to the group that uses it most |
| Amount of information | Keep one screen for everyone and make things easy to find in it, instead of splitting or hiding by role |
| Default action | The default goes to the more frequent case; the other gets a secondary action in the same place |
| Speed versus safety | Scale the safeguards to the size of the impact |
| Entry path | Several ways in, one destination screen |
| Needs that look alike with different reasons | Keep them as two features instead of merging them |

When none of these resolves it, do not decide. Raise it under "decisions needed".

### Direction

- Turn the principles into screen changes, written as "what stays" and "what is added".
- Write a scenario per group as an arrow chain and compare the step count with the baseline. With several groups, add one contact-point scenario.
- Put what cannot be decided here under "decisions needed", each with options, a recommendation, and the reason.
- Put risks to check before starting under "concerns", kept apart from decisions needed.

Keep the stage 4 reply to the core:

- The proposed direction in one or two sentences, then up to three principles, what stays and what is added, one scenario line per group with the step counts, decisions needed, and concerns.
- One table at most, for decisions needed. Concerns are three lines at most.
- Name screens and what the user sees on them. Leave component names, API fields, and file paths for when the user asks how it would be built.
- End by asking whether the user agrees with the direction.

### Questions to ask of every proposal

If any one fails, rework the proposal.

1. Can the reason for each block on the screen be stated in one line?
2. Is there an action the person can take after seeing that information? If not, remove it.
3. Does the scenario take more steps than the baseline? If so, treat it as a defect.
4. Does it add a tab, a page, or a dialog? Look first for a way to fit it where things already are.
5. Does it introduce a way of operating that differs from the current screen? Build on the current structure.
6. Does the same job look different elsewhere in the product? Match the shape and terms that already exist.
7. Does it create an exception to an existing policy or principle? Find a proposal that needs no exception.

Settle composition (what goes in and why) first, and appearance after that.

## Stage 5. Metric definition

Do this after the direction is settled. What to measure depends on what is changing.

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

Once the direction and metrics are settled, ask whether to build a mockup and wait. Without a clear yes, skip stage 7. Before the user agrees with the direction, neither ask nor build.

## Stage 7. Mockup (optional)

Before building, read these in the project code.

- Design system: color, type size, spacing, and radius values
- Components to be used: the real markup and classes of buttons, tables, tabs, inputs, badges, and so on
- For a specific-page improvement: every component and every piece of copy on that page

Rules:

- Reuse the existing design system by default. If the user approved a redesign, follow the agreed tokens, components and patterns. Get agreement for departures outside that scope.
- For a specific-page improvement, keep the page's current structure and change it from there.
- Add no subtext, explanatory sentences, or helper captions. Use only copy that exists on the current screen. When new copy is unavoidable, match the length and tone of the existing copy.
- Add no information block that was not asked for.
- Make it operable, with a way to switch between example cases. Label example data as example data.
- On handoff, note briefly what was reused as is and what is new.

## Stage 8. Documentation (optional)

Write a PRD when the user asks. Use a PRD-writing skill when one is available. Show the whole draft and publish exactly what was approved. Any edit needs approval again.

## Stage 9. Post-release measurement

Measure the stage 5 metrics again from the same source with the same formula. Give before, after, and difference for each metric in a table, split by group. For a metric that got worse, list candidate causes with evidence. Say so when the sample is small.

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

## Writing rules

These apply to every output. Before sending, run the check at the end of this section. If any item fails, fix the text and then send.

### Principles

- **Start with the point.** Give the conclusion first, with no warm-up sentence.
- **Keep the meaning.** Do not invent claims, examples, numbers, or opinions. Ask when something is unclear.
- **Make it easier to read without removing substance.** Strip jargon, long sentences, abstract nouns, and tangled structure.
- **Use active voice.** Make a person the subject. Do not let objects perform human verbs.
- **Make every sentence earn its place.** Cut empty qualifiers and warm-up phrases.
- **Be concrete.** Use names, numbers, dates, mechanisms, and examples. Write "saving drops from 6 clicks to 2" in place of "efficiency improves".
- **Portability test.** A sentence that could move unchanged to another person, company, or product is filler. Cut it or replace it with a fact specific to this subject.
- **Show, without telling the reader what to think.** Do not label a point important, surprising, or subtle. Let facts and consequences carry it.
- **Let verbs do the work.** "Made a decision" becomes "decided". "Has the ability to" becomes "can".
- **Leave the user's words alone.** When carrying over a sentence or quote the user wrote, do not polish it.

### Words to cut

English:

- Banned: delve, foster, leverage, utilize, facilitate, empower, streamline, robust, cutting-edge, paradigm shift, game changer, this is huge, this changes everything, tapestry, realm, beacon, multifaceted, meticulous, intricate, paramount, transformative, elevate, embark, supercharge, harness, ever-evolving
- Adverbs to cut when they add nothing: just, literally, honestly, simply, actually, truly, fundamentally, importantly, crucially, inherently, inevitably
- Phrases to cut when they delay the point: it's worth noting, it's important to note, at the end of the day, when it comes to, at its core, in today's world, in the age of, in the world of, the reality is, the truth is, in terms of, with regard to, in order to, going forward, in this article, let's dive in

For Korean text, apply the word lists in [Korean output vocabulary](assets/ko-vocabulary.md).

### Patterns to cut

Apply each pattern in both languages. See [Korean examples](assets/ko-vocabulary.md) for local equivalents.

- **Binary contrast.** "This is not X. It's Y." / "It's not just X but Y." State Y directly.
- **Throat-clearing openers.** "Here's the thing", "Let me be clear", "The uncomfortable truth is". Cut and state the point.
- **Faux-insight setups.** "What most people get wrong", "Here's what nobody tells you". Cut the setup and make the claim.
- **Colon reveals.** A noun phrase, a colon, then a dramatic reveal. Rewrite as a plain sentence. Colons are for lists, labels, and quotes.
- **Superficial analysis.** Trailing clauses such as "highlighting", "underscoring", "reflecting". Write the real consequence.
- **Importance puffery.** "Marks a pivotal moment", "plays a vital role", "stands as a testament". State the fact.
- **Interpretive metadiscourse.** "The key point is", "As you can see", "This distinction matters", "In other words". Delete when the point is already clear.
- **Weasel attribution.** "Experts agree", "studies show", "many argue". Name the source or cut the claim.
- **Fake-strong verbs.** "Serves as", "functions as". Use "is" and "has".
- **Synonym cycling.** When the clear word is right, repeat it.
- **Negative listing.** "Not a X. Not a Y. A Z." Say Z.
- **Dramatic fragmentation.** "That's it. That's the whole thing." Use complete sentences.
- **Robotic rhythm.** Avoid repeated sentence shapes, identical paragraph structures, and stacked short fragments.
- **Rhetorical setups.** "What if I told you", self-answered questions. Make the point.
- **Fake-profound kickers.** A final line that turns the point into a metaphor or aphorism. Delete it and end on the most concrete sentence.
- **Summary-recap endings.** "In conclusion", "Overall", followed by a restatement. End on the last concrete point or the next action.
- **Formatting slop.** Emoji in headings, bold scattered mid-sentence, bullets where two sentences would do, a heading over a two-sentence section.
- **Em dashes.** None in short text. One or two at most in long text.

### Pre-send check

1. Is the first sentence the point?
2. Are there no invented claims, numbers, or examples?
3. Are all the words to cut gone?
4. Are all the patterns to cut gone?
5. Does every general sentence pass the portability test?
6. Are the sentences active, with a person as subject?
7. Does the text end on a concrete point or a next action?
8. Does the formatting follow the content, with no decoration?
9. Is there no run of sentences with the same shape?
10. Would it sound natural read aloud to a sharp colleague?

Copy inside a mockup goes through the same check.
