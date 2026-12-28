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
