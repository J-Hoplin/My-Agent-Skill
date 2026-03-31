---
name: share-note-writer
description: Writes sharenote documents next to a task's spec.md at the end of a session. Generates frontend/backend/team notes only when needed, and keeps content focused on what was actually done in spec.md.
---

# share-note-writer

This skill is intended to be used **at the very end of a session**, after implementation is complete.

It creates share notes under the same directory as the task's `spec.md`, in a `sharenotes/` subdirectory:

- `{summary}-frontend.sharenote.md`
- `{summary}-backend.sharenote.md`
- `{summary}-team.sharenote.md`

## Preflight (hard requirement)

This skill assumes the agent already knows:

- The **path** to the task’s `spec.md`
- The **task context** from `spec.md` (what was planned, what was implemented, what changed)

If the agent does not know the `spec.md` path (or did not read it), the agent must:

1. Tell the user (in Korean) that the skill cannot be used because `spec.md` is not identified in the current session.
2. Ask the user for the `spec.md` path using the spirit of the `ask-user-question` skill:
   - Ask a single focused clarification question
   - Provide concise options + an “Other” option for free-text
3. If the user cannot provide it, stop without generating documents (warn that accuracy is not possible).

## Core writing principle (most important)

All notes must be **centered on what was actually done for this task**, as defined by `spec.md`.

- Do not write general project documentation.
- Do not include unrelated changes.
- Prefer concrete, verifiable statements tied to the task.

## Decide what to write (selective generation)

Create each document only if needed:

- **Frontend sharenote**: only if there is a frontend integration change/new integration that a frontend implementer must know.
- **Backend sharenote**: only if a new backend concept/tech/pattern was introduced that should be shared.
- **Team sharenote**: write a summary for the team so that non-engineers can understand what changed and what to expect.

If it is ambiguous whether a doc is required, ask the user before generating it.

## Common rules (apply, but do not copy into the output)

- Add style constraints: all bullet points must end with “~입니다/합니다”.
- Response Spec must include a JSON example.
- The “주의사항 / Breaking Change” section must include a mandatory “동작 원리” explanation.
- When “케이스별 평가” is used, it must follow the fixed order: **조건 → 대상 → 수집 → 결과** and must include a Default case.

## Frontend sharenote: case-based vs general behavior

Some frontend integrations require case-based behavior documentation (e.g., response differs depending on parameters).

Rules:

- If the task introduces behavior that differs by **input conditions**, use the **case-based format**.
- If behavior does not vary meaningfully by conditions, write a **general “동작 원리”** explanation instead.
- In either case, keep the content tied to this task’s `spec.md` scope.

## Templates

Use these templates (Korean outputs):

- `assets/frontend.sharenote.template.md`
- `assets/backend.sharenote.template.md`
- `assets/team.sharenote.template.md`

