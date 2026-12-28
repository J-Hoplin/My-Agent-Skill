---
name: github-issue-agent
description: "Triage assigned GitHub issues, deduplicate and dispatch approved work, or implement one issue selected by autonomous-workflow."
metadata:
  compatibility: "Claude (claude.ai + GitHub MCP), Claude Code (bash + MCP or gh CLI), OpenAI Codex (bash + gh CLI or GitHub REST API)"
---

# GitHub Issue Triage & Agent Dispatch

## Selected issue from autonomous-workflow

When the coordinator supplies an approved issue, use only this section. Verify the repository, issue, current body, comments and relevance. Return conflicting scope to the coordinator. Work only on the assigned change, in the guarded checkout prepared through `create-pr`. Follow the approved plan, run scoped tests and return the patch, evidence and risks. The coordinator owns dispatch via `autonomous-orchestration`, approvals, integration, commit, push, PR and review. Skip the standalone phases and prompt templates below, including assigned-issue discovery, comments, closures, issue branch naming and repeated approvals.

## Standalone triage

For direct requests to triage or handle assigned issues, read [the standalone procedure](references/standalone.md). Preserve its confirmation gates and stop at the requested phase.
