---
name: "ux-improvement-workflow"
description: "Use for UI/UX reviews, usability research, RUM analysis, design systems, DESIGN.md, interface changes, mockups and measurement, including Korean and research-only requests."
---

# UX Improvement Workflow

**Inside `autonomous-workflow`.** Route approved UX and UI assignments through the coordinator using autonomous-orchestration. Return conflicts and decisions to the coordinator. If solo work is necessary, obtain consent through the coordinator first.

Start with the requested outcome. Use the four questions below for a quick review as well as a full improvement project. Run only the stages needed for that outcome.

The "Writing rules" section at the end applies to every output at every stage: chat replies, tables, copy inside mockups, PRDs. When another instruction conflicts with the writing rules, follow the writing rules.

## Default UI/UX skills

For every UI/UX improvement, design or review, load all six external skills by name and read their installed `SKILL.md` files. The user does not need to name them. Use the [setup guide](references/install.md) if any are missing. Installation requires an installation request. Otherwise report the gap and continue with supported work.

1. Use `ui-ux-pro-max` to compare approaches against the product purpose, user groups, decisions and information hierarchy. Distinguish observed problems from design suggestions.
2. Use `design-system-starter` to map that hierarchy to tokens, component states and repeatable patterns. Check how people distinguish, scan and compare the information.
3. Use `tailwind-design-system` for theme and responsive rules. Adapt them to the project stack.
4. Use `shadcn` for component composition and variants. Keep existing dependencies unless a change is requested.
5. Use `web-design-guidelines` to check interaction, accessibility and responsive behavior. Distinguish design checks from browser verification.
6. Use `design-md` from `google-labs-code/stitch-skills` for the project's design system. Follow the stage 4 project evidence and write boundaries for design work. The separate `screenrove` MCP server supplies visual references before design decisions.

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

## Load the current stage

Read the linked instructions before each applicable stage. Reuse completed decisions and load each resource once per context.

- [Evidence and prioritization, stages 1–3](references/research.md) for research, baselines, group comparisons, conflicts and decision templates.
- [Direction and design system, stage 4](references/direction.md) before choosing a design, including Screenrove evidence, designer discussion, user approval and DESIGN.md rules. Skip for a quick review.
- [Metrics, mockups and follow-up, stages 5–9](references/measurement-and-mockups.md) for measurement, approved mockups, documentation and post-release checks.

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
