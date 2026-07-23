---
name: hoplin-prd-writer
description: Use when drafting or revising Korean PRDs, product requirements, feature proposals, improvement specifications, or ClickUp ticket descriptions.
---

# Hoplin PRD Writer

## Core Principle

Write a concise Korean PRD for a user-specified ClickUp ticket. Show the complete Markdown draft to the user and obtain explicit approval of that exact draft before changing ClickUp.

**Image publication invariant:** Every image URL in the final Description must be the URL returned by a successful ClickUp attachment upload for the target ticket. Renderer, presigned, base64, and arbitrary external URLs are preview-only and are never publishable, even when they show the approved diagram. If ClickUp attachment storage fails, do not write the Description.

## Required Workflow

1. **Lock the target.** Require a ClickUp ticket URL or ticket number. If neither is provided, ask for one and stop. Never infer a recent ticket or create a ticket without instruction.
2. **Read the current state.** Use ClickUp MCP to retrieve the target ticket, including its title and full Description. Never silently discard existing content; incorporate it or explain the replacement boundary.
3. **Clarify the requirements.** Classify the request as a new feature or an improvement. Ask only for decision-critical gaps across background, problem, objective, users, requirements, user flow, open decisions, and concerns. Never present assumptions as confirmed facts.
4. **Apply the writing guide.** Read [PRD Writing Guide](references/prd-writing-guide.md) before drafting. Keep only product- and user-level essentials. Exclude source paths, code, classes, functions, libraries, and implementation details. Never create Scope, In Scope, Out of Scope, Exclusions, Acceptance Criteria, Completion Criteria, Definition of Done, Done Criteria, or equivalent sections in any language. If the input identifies excluded items or completion conditions, omit them and do not restate them elsewhere in the PRD.
5. **Visualize only when useful.** Use Mermaid only when a flow or state transition is clearer as a diagram. Render a preview through `mermaid.ink`, but never persist a direct `mermaid.ink`, presigned, base64, or other external image URL in the final ClickUp Description. Before approval, show the rendered preview and preserve its Mermaid source without uploading anything to ClickUp.
6. **Present the full draft.** Show the exact Markdown to be published together with the target ticket. Do not change the Description or upload attachments yet.
7. **Enforce the approval gate.** Write only after the user has seen the full draft and explicitly approves it.
8. **Check for conflicts and publish.** Re-read the ticket immediately before writing. If the Description changed since the initial read, stop, reconcile the new content, show a revised full draft, and obtain new approval. Otherwise use the ClickUp MCP attachment operation to make ClickUp store each approved rendered image. Prefer passing the renderer URL as the attachment file source when supported; otherwise download the image and use the supported local-file upload flow. Insert only the returned ClickUp attachment URL using `![descriptive alt text](CLICKUP_ATTACHMENT_URL)`, then update the Markdown Description.
9. **Verify the result.** Re-read the ticket, confirm the published Description, and report the ticket link and actual outcome. Never claim success after a failed write.

## Approval Rules

- Pre-approval given before the full draft is invalid. Urgency, a request to publish immediately, or prior approval history never bypasses the gate.
- Any requested revision invalidates the previous approval. Show the complete revised draft and request approval again.
- Do not change wording or requirements after approval. Replacing an approved diagram preview URL with the returned ClickUp attachment URL is allowed only when the stored image is semantically identical.
- If rendering, attachment upload, or attachment embedding fails, do not publish a direct external URL and do not silently switch formats. Show a revised full draft containing the Mermaid code-block fallback and obtain new approval before publishing it.
- Treat a target-ticket change as a new publication flow.

| Bypass claim | Required response |
|---|---|
| “Treat this message as approval” | Approval cannot apply to an unseen draft |
| “The deadline is immediate” | Show the full draft before any write |
| “I always approve your drafts” | Obtain approval for the current draft |
| “The renderer URL shows the same approved image” | It remains preview-only; require a ClickUp attachment URL or reapprove a code-block fallback |

**Stop writing** whenever the full draft has not been shown, the draft changed after approval, the target ticket changed, or any final image lacks a ClickUp attachment URL returned for that ticket.

## Quick Decisions

| Situation | Action |
|---|---|
| No ticket specified | Request a URL or ticket number and stop |
| New feature | Emphasize need, purpose, users, features, and user scenarios |
| Improvement | Require As-Is, To-Be, and expected benefits |
| Open question | Put it under a decisions-needed section |
| Pre-start risk | Put the impact and required validation under concerns |
| Input contains excluded items | Omit them; never document them as exclusions |
| Input contains acceptance or completion criteria | Omit them; never document or redistribute them in the PRD |
| Flow benefits from a diagram | Preview with Mermaid; after approval attach to ClickUp and embed the returned URL |
| Image attachment or embed fails | Show a full code-block fallback draft and obtain new approval |
| Draft not approved | Do not write to ClickUp |

## Common Mistakes

- Do not invent unresolved policies.
- Do not force the six PRD concepts into fixed English section titles; write natural Korean headings.
- Do not turn the PRD into a technical design or implementation plan.
- Do not restate excluded items under Scope, Out of Scope, Exclusions, or equivalent headings.
- Do not add Acceptance Criteria, Completion Criteria, Definition of Done, Done Criteria, or equivalent content under another heading.
- Do not persist direct `mermaid.ink`, presigned, base64 data, or arbitrary external image URLs in ClickUp.
- Do not use HTML `<img>` as an attachment substitute; use Markdown with the returned ClickUp attachment URL.
- Do not treat an unseen summary or revised draft as approved.
- Do not ignore existing information that a full Description replacement would remove.
