# PRD Writing Guide

## Contents

- [Writing Style](#writing-style)
- [Semantic Checklist](#semantic-checklist)
- [New Feature Structure](#new-feature-structure)
- [Improvement Structure](#improvement-structure)
- [User Story Guidance](#user-story-guidance)
- [Mermaid Guidance](#mermaid-guidance)
- [Final Quality Check](#final-quality-check)

## Writing Style

- Write the final PRD entirely in Korean.
- Lead with the conclusion and the core problem.
- Use short paragraphs, bullets, and numbered lists.
- Make the user experience and product policy understandable without implementation code.
- Omit empty or low-value sections.
- Separate confirmed decisions, decisions still needed, and concerns.
- Product-facing screen and menu names are allowed. Exclude source paths, classes, functions, code fragments, libraries, and implementation choices.
- Never create Scope, In Scope, Out of Scope, Exclusions, or equivalent sections in any language.
- When the input identifies excluded items, omit them from requirements and never move or repeat them in another PRD section.
- Never create Acceptance Criteria, Completion Criteria, Definition of Done, Done Criteria, or equivalent sections in any language.
- When the input contains acceptance or completion conditions, omit them and never move or repeat them in another PRD section.

Follow the concise background, objective, requirements, and decisions style represented by ClickUp tickets `PR-4172`, `PR-4165`, `PR-4220`, and `PR-3899`. Adapt the structure to the topic instead of copying one ticket mechanically.

## Semantic Checklist

Cover these meanings only when relevant:

- **Executive Summary:** What changes and why it matters.
- **Problem Statement:** Who experiences which current problem.
- **Goals & Objectives:** The intended user, product, or operational outcome.
- **User Personas:** The affected user or operational role.
- **Features & Requirements:** Observable behavior, product policy, states, and exceptions.
- **User Stories:** The user context, action, and resulting value.

These are semantic checks, not mandatory English headings. Render section headings naturally in Korean.

## New Feature Structure

Use this as a semantic outline and render every heading and sentence in Korean:

```markdown
# [Feature title]

## Summary
Explain what will be built and the intended result in two to four sentences.

## Background and Problem
Explain why the feature is needed and the user's current problem.

## Purpose and Goals
Describe the intended product, user, or operational outcomes.

## Primary Users
Describe the core role and its need.

## Features and Requirements
List observable behavior, policies, states, and exceptions by importance.

## User Scenario or Flow
Describe the starting context, core actions, and outcome.

## Decisions Needed
List choices that require team or owner agreement.

## Concerns
List risks and constraints that must be checked before starting.
```

## Improvement Structure

Use this as a semantic outline and render every heading and sentence in Korean:

```markdown
# [Improvement title]

## Summary

## Background and Problem

## As-Is
Describe the current user experience, operation, policy, or constraint.

## To-Be
Describe the changed user experience, operation, policy, or state.

## Improvement Goals and Expected Benefits
Describe expected improvements in user convenience, operational efficiency, or quality.

## Key Requirements

## User Scenario or Changed Flow

## Decisions Needed

## Concerns
```

## User Story Guidance

When useful, express only the central interaction using this pattern, translated naturally into Korean:

> As `[user role]`, I need to `[action]` in order to `[purpose]`, so that I gain `[result or value]`.

Do not manufacture multiple repetitive stories.

## Mermaid Guidance

- Treat every renderer or external image URL as preview-only. Semantic equivalence to the approved diagram does not make that URL publishable.
- Use Mermaid for user flows, state transitions, or responsibility flows involving at least three related elements.
- Do not turn simple lists into diagrams.
- Keep labels short and exclude implementation paths or function names.
- Render a preview through `mermaid.ink` and retain the Mermaid source.
- Do not attach anything to the target ClickUp ticket before approval.
- Never use a direct `mermaid.ink`, expiring presigned, base64 data, or arbitrary external image URL in the final Description.
- After approval, make ClickUp store the rendered image through its attachment operation.
- Use the returned attachment URL in Markdown: `![descriptive alt text](CLICKUP_ATTACHMENT_URL)`.
- Confirm that the attachment belongs to the target ticket before updating the Description.
- Do not use HTML `<img>` as a fallback.
- If rendering, attachment upload, or embedding fails, prepare a revised full draft with a `mermaid` code block ending in `%% end`; obtain new approval before publishing that fallback.

## Final Quality Check

- Does the opening make the background and purpose immediately clear?
- Is the problem concrete from a user or operational perspective?
- Are goals expressed as outcomes rather than a feature list?
- Is the need for a new feature, or the As-Is/To-Be for an improvement, explicit?
- Are primary users and interactions visible?
- Are requirements observable behaviors and policies?
- Are decisions needed and concerns separated?
- Are code and implementation details removed?
- Are all scope and exclusion sections and excluded items absent?
- Are all acceptance, completion, and definition-of-done sections and conditions absent?
- Does every embedded image use a ClickUp attachment URL rather than an external renderer URL?
- Is the document concise and free of repetition?
