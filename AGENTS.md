# Installing My Agent Skills

For a full harness or UI/UX installation, follow [the UI/UX setup guide](ux-improvement-workflow/references/install.md). Install the requested repository skills and check the six external skills (including `design-md`) and the `screenrove` MCP server separately. The repository wildcard covers neither. Reuse working installs, add only missing dependencies and verify each client. Report pending OAuth without handling credentials. Preserve the requested agent list and installation scope. Never create a product `DESIGN.md` during setup. Do not install dependencies during a review or an unrelated single-skill installation.

For the delivery workflow, install `autonomous-*` together with `hoplin-prd-writer`, `github-issue-agent`, `create-pr`, `pr-review-loop` and `ux-improvement-workflow`. Preserve project and user PRD preferences outside the installation. Orca's own `orchestration` guide comes from its host. Native Codex and Claude Code do not require Orca. Setup does not authorize worker dispatch or publication.

# Checking harness changes

Run `python3 -B -m unittest discover -s tests -v` before publishing. Add a reproducer for every fixed regression. For changes to routing, permissions or recovery, follow [the evaluation guide](benchmarks/README.md) and report untested behavior. Never raise a budget or change the expected decision merely to pass CI. Explain any intentional baseline change with before/after evidence.
