---
name: "ux-improvement-workflow"
description: "Use by default for UI/UX improvements, design systems, DESIGN.md, visual and interaction design for new or existing interfaces, mockups and screen reviews, including research-only and no-change decisions. Sharpens the situation and pain points the user defines with evidence from Slack, Datadog RUM, logs and code, maps where user groups' needs overlap and conflict, agrees on a direction, defines metrics that show whether the change worked, and builds a mockup only on request with the agreed design system. Use whenever the conversation turns to UX or usability improvement, a screen that is hard or annoying to use, usage-pattern or RUM analysis, measuring the effect of a UX change, or reworking the UI/UX of a specific page, even if the user never names the skill. Match equivalent requests in Korean."
---

# UX Improvement Workflow

Start with the requested outcome. Use the four questions below for a quick review as well as a full improvement project. Run only the stages needed for that outcome.

The "Writing rules" section at the end applies to every output at every stage: chat replies, tables, copy inside mockups, PRDs. When another instruction conflicts with the writing rules, follow the writing rules.

## Default UI/UX skills

For every UI/UX improvement, design or review, load all six external skills by name and read their installed `SKILL.md` files. The user does not need to name them. Use the [setup guide](references/install.md) if any are missing. Installation requires an installation request. Otherwise report the gap and continue with supported work.

1. Use `ui-ux-pro-max` to compare approaches against the product purpose, user groups, decisions and information hierarchy. Distinguish observed problems from design suggestions.
2. Use `design-system-starter` to map that hierarchy to tokens, component states and repeatable patterns. Check how people distinguish, scan and compare the information.
3. Use `tailwind-design-system` for theme and responsive rules. Adapt them to the project stack.
4. Use `shadcn` for component composition and variants. Keep existing dependencies unless a change is requested.
5. Use `web-design-guidelines` to check interaction, accessibility and responsive behavior. Distinguish design checks from browser verification.
6. Use `design-md` from `google-labs-code/stitch-skills` for the project's design system. Follow the project evidence and write boundaries below. The separate `screenrove` MCP server supplies visual references before design decisions.

Apply these within the stages below. Preserve the requested scope, approval steps and project constraints. A review alone does not authorize a mockup or code changes.

## Four questions for every UI/UX result

Lead with the conclusion. Explicitly state and answer these four questions in the user's language, even for research only, a simple review, or a recommendation to keep the current design. For a short request, use one short question and answer per line. Integrate them into longer findings and approval summaries. Keep them in the explanation, outside the interface itself.

1. **Who needs to finish what, and why?** State the platform or product purpose, actual users, task and observable completion condition.
2. **What must they decide, and what do they need to see?** Name the decision that leads to completion. Explain which information stays visible, appears under which condition, belongs in details or is excluded, and why. Account for the cost of missing a cue.
3. **How should the design system express that information, and why?** Map each decision cue to the existing or proposed system, semantic tokens, component states and interaction patterns. Explain the fit, including why to keep a pattern or justify the upkeep of a new variant.
4. **How can users find, compare and distinguish those cues, and how will we verify it?** Check hierarchy, scanning and navigation, table or visualization choice, states beyond color alone, contrast, accessibility and responsive layout. Give a concrete task and pass condition tied to the decision. Separate observed results from proposed checks.

Trace the same task through all four answers. Cite evidence, label assumptions, mark unverified points and distinguish decisions needing approval. If a choice does not apply, say why. A screenshot can show a hierarchy but cannot confirm token names, keyboard behavior or task success. Reuse known answers. Ask only for missing evidence or decisions that block the next authorized step.

### When a failure could change the decision

Test the recommendation against a plausible counterexample. Apply only relevant checks, including risks outside this list. Fold the consequence and remedy into the affected answer.

- For data comparisons, check source, freshness, units and periods. Distinguish zero from loading, empty, partial, stale or failed results so users know when to wait, retry or avoid acting.
- For restricted or consequential actions, check what each role may see and do, how to prevent a costly mistake and how to recover without losing input or submitting twice.
- Where space or input methods vary, try long translations, zoom, narrow screens and keyboard or assistive navigation. Check that labels, focus and comparison context survive.

## Working principles

- **The user defines the problem.** Never invent the situation or the pain points. Analysis built on an invented problem has to be redone.
- **Say when there is no evidence.** Do not fill gaps with guesses. Distinguish direct observations, measurements, estimates and reported experience.
- **Reuse evidence and approvals.** Check available material before asking about a decision.
- **Agree on direction in words first.** A screen drawn before agreement has no visible purpose.
- **Preserve user approvals.** Pause at applicable decisions in stages 0, 2, 4, 5 and 6 only if still unresolved.
- **When a choice is needed, give the options, a recommendation, and the reason.** Separate what can be decided now from what someone else has to confirm.
- **Lead with the conclusion.** Keep evidence short and add more when asked.
- **Keep answers concise.** Name the relevant design choices. Save implementation details, raw breakdowns and secondary findings for follow-up.
- **Check what a screen shows before saying it.** A statement that a screen has or lacks something is written only after reading the component that renders that screen, or looking at the screen itself. A leftover type, label key, or unused query in the code does not show that something is on screen. Without the screen or its rendering code, mark the claim unverified. Ask for access or a screenshot only if the review cannot proceed.
- **Reply in the user's language.**
- For Korean replies, read the [Korean output vocabulary](assets/ko-vocabulary.md) and use its preferred terms, word lists, and examples consistently.

Skip stages the conversation has already completed. If the user comes back after release asking whether things improved, go straight to stage 9.

## Stages at a glance

| Stage | What happens | Output | Exit condition |
|---|---|---|---|
| 0. Input check | Identify scope and available evidence | Review or input summary | Deliver the supported review or proceed with enough context |
| 1. Evidence gathering | Collect evidence from Slack, RUM, logs, and code | Evidence list with sources | Each pain point has evidence or is marked "no evidence" |
| 2. Sharpening | Pin down the pain points, per-group usage patterns, and current values | Group comparison table, sharpened problem list, current values | The user confirms it is right |
| 3a. Contact points and conflicts | When there are two or more groups | Contact-point list, conflict table | Each conflict has both positions and a severity |
| 3b. Prioritization | When there is one group | Priority list | Each rank has evidence |
| 4. Principles and direction | Inspect references and compare proposals | Direction, unresolved choices and scenarios | User approves direction and system before recording them in scope |
| 5. Metric definition | Define the metrics that show whether it improved | Metric table, instrumentation plan | Each pain point has at least one metric |
| 6. Mockup check | Check for an explicit request | Scope decision | Skip unless requested |
| 7. Mockup (optional) | Build with the agreed design system | Mockup | Passes the mockup rules |
| 8. Documentation (optional) | Write a PRD when asked | PRD draft | Approved exactly as drafted |
| 9. Post-release measurement | Measure again the same way after release | Before/after comparison | Each metric has a before and an after value |

When the user says something is wrong at stage 2 or 4, go back to that stage's analysis instead of adjusting the screen or the wording. First work out whether the objection is about appearance or about direction.

## Stage 0. Input check

- **Review or research only.** With a screen, screenshot, rendering code or other reviewable material, examine it immediately. Answer all four questions from available evidence and mark only the gaps. A missing complaint, KPI or user profile does not block the review. If the target itself is missing, ask for the smallest useful input. Stop at the requested finding. Do not wait for external references or write design files.
- **Design, design system or improvement.** First locate and read the `DESIGN.md` that governs the target app or package and any inherited guidance. Follow project conventions and exclude skill examples, dependencies and unrelated products. Compare the document with current components and tokens. Surface conflicts before changing the system. Use the brief, existing product and authorized evidence to establish the task, affected groups and any observed friction. A new design can start from a goal. Never invent a complaint. Continue supported work and pause only the part that depends on a missing answer.

Use stage 1 selectively for investigation, including research-only requests. These questions and stages do not authorize extra agents, files, installations, external actions or mockups.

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

## Stage 4. Principles and direction

### Inspect references before deciding

For UI/UX design, including design systems and mockups, use the `screenrove` MCP server before selecting a direction. Respect user opt-outs and access limits. Send only generic public terms in every field, including `context`. Never send private names, URLs, screenshots, code, user data or internal requirements.

1. Call `search_screens` for the task, state or comparison problem. Pick relevant results and call `get_screen_image` with each selected result’s `id` as `screenId`. Inspect the actual images. Search descriptions and thumbnails alone cannot establish a visual finding.
2. Cite the returned page link, screen ID and capture date for each reference used. Describe what was visible and explain why to adopt, adapt or reject the pattern for the user's decision and visibility checks. For example, an empty list may need a create action on first use and a clear-filters action after a search. Check which state the evidence supports.
3. If search, authentication or image access fails, results do not fit, or external use is excluded, state what was skipped or unverified. Continue from separately identified project evidence or approved references. Never claim to have seen an unavailable screen or treat a reference as product policy.

### Design discussion

For design and mockup work, settle the four answers before drawing. When authorized and available, have the UX and UI designers discuss all four questions and cross-review each other's proposals. UX checks task completion, decision risks and information priority. UI checks how the system represents those priorities across states and layouts. Each challenges the other's choices against the same scenario. Resolve conflicts together and agree on the system and checks where the evidence allows.

Without delegation authority or available designers, one agent performs both passes, labels the two perspectives and reports its own recommendation. Never claim independent agreement. In either case, summarize conflicts, alternatives, evidence, tradeoffs, the resolution and its rationale. Identify what the designers agreed on or what the single agent recommends. Bring unresolved choices to the user. Designer agreement cannot replace user approval.

### Principles

For each task, conflict or pain point, write one sentence stating what to follow. If a proposed screen cannot be judged against the principle with a yes or no, rewrite the principle.

Use these starting points only within access, accessibility and safety constraints. Look for an arrangement in which neither side gains an unnecessary step.

| Kind of conflict | How to resolve it |
|---|---|
| Screen layout | Fit the screen to the group that uses it most |
| Amount of information | Share common cues and show additional detail only when relevant and permitted |
| Default action | The default goes to the more frequent case; the other gets a secondary action in the same place |
| Speed versus safety | Scale the safeguards to the size of the impact |
| Entry path | Several ways in, one destination screen |
| Needs that look alike with different reasons | Keep them as two features instead of merging them |

When none of these resolves it, do not decide. Raise it under "decisions needed".

### Direction

- Turn the principles into screen changes, including what stays, changes or can be omitted and why.
- Write a scenario per group as an arrow chain and compare the step count with the baseline. With several groups, add one contact-point scenario.
- Put what cannot be decided here under "decisions needed", each with options, a recommendation, and the reason.
- Put risks to check before starting under "concerns", kept apart from decisions needed.

Keep the stage 4 reply to the core:

- The proposed direction in one or two sentences, then up to three principles, the four answers, one scenario line per group with available step counts, decisions needed, and concerns.
- One table at most, for decisions needed. Concerns are three lines at most.
- Name screens and what the user sees on them. Leave API fields and file paths for when the user asks how it would be built.
- Confirm the direction and design system with the user before handoff. Reuse earlier approval when it covers both.

### Questions to ask of every proposal

Rework proposals that fail these checks or surface the tradeoff for approval.

1. Can the reason for each block on the screen be stated in one line?
2. Does the information support a decision, orientation, verification or recovery? Keep needed read-only cues even without a direct action.
3. Can extra steps be removed without increasing errors or weakening safeguards? Explain any necessary friction.
4. Does it add a tab, a page, or a dialog? Look first for a way to fit it where things already are.
5. Does it introduce a way of operating that differs from the current screen? Build on the current structure.
6. Does the same job look different elsewhere in the product? Match the shape and terms that already exist.
7. Does it create an exception to an existing policy or principle? Find a proposal that needs no exception.

Settle composition (what goes in and why) first, and appearance after that.

### Record the approved system before building

For design and design system work, after user agreement and within authorized project edits, use `design-md` to update the governing `DESIGN.md` in place. Preserve unrelated content and local changes. If absent, create it at the project's designated location or the target app root. Follow repository edit safeguards first. For read-only, chat-only or installation requests, leave files untouched. Keep any requested proposal in chat.

Use the project title in the design system heading. Use verified Stitch metadata and screens when available and authorized. Without Stitch, apply the same document format to project code, tokens and approved material. Fill the Project ID field only from verified metadata. Mark missing IDs, values or observations as unavailable. Never import example IDs, colors or claims.

Follow the skill's five sections. In **Visual Theme & Atmosphere**, connect purpose, users, completion, information hierarchy and visibility checks to visual density. In **Color Palette & Roles**, give semantic names, confirmed hex values, roles and contrast requirements. In **Typography Rules**, explain type scale and hierarchy. In **Component Stylings**, describe interaction patterns, states, shape and elevation. In **Layout Principles**, cover spacing, alignment, comparison and responsive behavior. Distinguish approved choices from open questions.

Use the approved document for requested mockups and implementation. Verify the resulting screens against its rules and the four answers. Report deviations and untested states. If files are out of scope, use the approved brief in context and never claim a document was saved.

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
- **Keep the meaning.** Do not invent claims, examples, numbers, or opinions. Mark uncertainty and ask only about blockers.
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
- **Rhetorical setups.** "What if I told you", questions used only for effect. Keep the four substantive questions and answers.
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
11. Does the UI/UX result state and answer all four questions, including gaps, without claiming checks or consensus that did not happen?

Copy inside a mockup goes through the same check.
