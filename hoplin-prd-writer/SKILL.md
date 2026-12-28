---
name: hoplin-prd-writer
description: "Draft or revise Korean PRDs and manage one-time, project or global destinations for issues, tickets and Markdown."
---

# Hoplin PRD Writer

## Core Principle

Write a concise Korean PRD for the resolved destination, normally a GitHub issue in the current repository. A request to draft alone stays in chat. Show the complete Markdown draft and obtain explicit approval of that exact draft before writing, updating, or appending anything at the destination.

Read [Destination settings](references/destination.md) before resolving or changing a target. Apply the current request, project, user and built-in defaults in that order. Separate saving a preference from permission to publish. In an approved workflow, use the coordinator's resolved target and return the draft and proposed operation to the coordinator. Workers never publish independently.

For ClickUp images, keep the original attachment rule. Only after approval, upload the approved image to the exact ticket, verify ownership and embed only the returned durable attachment URL. If the upload fails, stop before updating the description. Reapprove any fallback format.

**Publication invariant:** Final content must be valid for the destination and must not contain preview-only, expiring, base64, or invented asset URLs. If the destination cannot store an approved image, use an approved Mermaid code block or obtain approval for a revised draft without the image.

## Required Workflow

1. **Lock the target.** For GitHub Issues, verify the identity of any supplied issue. For GitHub without an explicit issue, search the verified repository for related open and closed issues, checking current scope and release status. Check actual behavior, scope and ownership beyond title similarity. Show the number, title and proposed edit boundary for a matching open issue. Prefer reuse without editing another author’s text. If several match, ask which to use. For no match propose a new issue with a title and body. Resolve a closed match before duplicating or reopening it. Failed searches cannot establish absence. For other providers identify the exact record or creation container. Keep drafting when only publication is blocked.
2. **Read the current state.** For an existing target read its current title, body and relevant discussion. Reuse an accurate PRD unchanged or propose a bounded PRD section preserving unrelated text. For a new comment, read the parent issue or pull request and existing comments; preserve them and draft only the new comment. For an editable body, description, document, or file, never silently discard existing content; incorporate it or explain the replacement boundary.
3. **Clarify the requirements.** Classify the request as a new feature or an improvement. Ask only for decision-critical gaps across background, problem, objective, users, requirements, user flow, open decisions, and concerns. Never present assumptions as confirmed facts.
4. **Apply the writing guide.** Read [PRD Writing Guide](references/prd-writing-guide.md) before drafting. Keep only product- and user-level essentials. Exclude source paths, code, classes, functions, libraries, and implementation details. Never create Scope, In Scope, Out of Scope, Exclusions, Acceptance Criteria, Completion Criteria, Definition of Done, Done Criteria, or equivalent sections in any language. If the input identifies excluded items or completion conditions, omit them and do not restate them elsewhere in the PRD.
5. **Visualize only when useful.** Use Mermaid only when a flow or state transition is materially clearer as a diagram. Prefer an approved Mermaid code block for Markdown destinations that support it. Never publish renderer, presigned, base64, or arbitrary external image URLs.
6. **Present the full draft.** Show the exact Markdown to be published together with the exact destination and publication location. Do not write, update, append, upload, or attach anything yet.
7. **Enforce the approval gate.** The coordinator can collect approval for this exact draft, location and operation alongside the execution plan. Reuse that approval without a second prompt.
8. **Check for conflicts.** Immediately before creating, repeat duplicate checks. If a match appeared, pause creation and confirm the revised target. After uncertain writes reconcile remote state before retrying. For updates re-read the destination and its relevant context immediately before writing. If the content or discussion changed since the initial read, stop, reconcile the new state, show a revised full draft, and obtain new approval.
9. **Publish through the destination.** Use the supported operation that matches the requested location. Add a new comment when the user requested a comment; do not replace the issue or pull request body. For a new issue create the approved title and body once. Update only the approved location.
10. **Verify the result.** Re-read the destination, confirm the published Markdown and location, and report the link or file path and actual outcome. Never claim success after a failed write.

## Draft boundaries

Approval applies only to the exact draft and location the user saw. Neither urgency nor past approval covers an unseen or revised draft. Reconfirm changed content, format or location. Only an identical approved preview may be replaced with its verified ClickUp attachment URL.

Write natural Korean headings. For new features explain need, purpose, users and scenarios. For improvements show As-Is, To-Be and expected benefits. Separate unresolved decisions from risks and required validation. Never invent product policy.
