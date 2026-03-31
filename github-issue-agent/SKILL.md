---
name: github-issue-agent
description: >
  Automatically triages GitHub issues and dispatches sub-agents per issue.
  Fetches issues assigned to the current user, deduplicates and merges similar ones,
  evaluates validity with comments, creates git worktrees per issue, and runs
  sub-agents with a Plan → confirm → implement → push-confirm workflow.
  Trigger when user says: "triage my issues", "handle assigned issues", "run the issue agent",
  "create branches for my issues", "process assigned issues", "automate issues", etc.
  Always use this skill when a GitHub MCP server is connected or gh CLI is available.
compatibility: "Claude (claude.ai + GitHub MCP), Claude Code (bash + MCP or gh CLI), OpenAI Codex (bash + gh CLI or GitHub REST API)"
---

# GitHub Issue Triage & Agent Dispatch

An end-to-end skill that takes issues from triage to per-issue worktree branches.
Each phase runs in sequence with mandatory user confirmation at critical points.

---

## Environment Detection

At startup, detect the available tooling automatically.

```
Priority order:
1. GitHub MCP tools (list_issues, create_issue_comment, etc.) available -> MCP mode
2. gh CLI installed -> gh CLI mode
3. curl + GITHUB_TOKEN env var present -> REST API mode
4. None available -> guide user on setup and stop
```

**Detection checklist:**

- [ ] Extract owner/repo from `git remote get-url origin`
- [ ] Resolve GitHub user ID (MCP: `get_me`, CLI: `gh api user`, otherwise ask user directly)
- [ ] Confirm which tooling is available

> **Claude Code / Codex**: run `git remote get-url origin` in bash
> **Claude (claude.ai)**: use GitHub MCP tools, or ask user for owner/repo/githubID directly

---

## Phase 1: Fetch Assigned Issues

Retrieve all open issues in the current repo assigned to the current user.

### MCP mode

```
list_issues(owner, repo, assignee=MY_GITHUB_ID, state="open")
```

### gh CLI mode

```bash
gh issue list --repo OWNER/REPO --assignee MY_GITHUB_ID --state open --json number,title,body,labels,createdAt
```

### REST API mode

```bash
curl -H "Authorization: token $GITHUB_TOKEN" \
  "https://api.github.com/repos/OWNER/REPO/issues?assignee=MY_GITHUB_ID&state=open"
```

If no issues are found, print "No assigned issues found." and exit.
Show the issue list to the user and confirm before proceeding to Phase 2.

---

## Phase 2: Deduplicate and Merge Issues

Analyze the fetched issues for duplicates or near-duplicates and consolidate them.

### Similarity criteria

- **Title**: 80%+ keyword overlap
- **Body**: Same reproduction steps, error messages, or affected component
- **Labels**: Same bug/feature category
- **Component**: Same file, module, or service targeted

### Merge process

1. Present similar issue groups to the user
2. **User decides whether to merge** — do not auto-close anything
3. If merge is approved:
   - Add a summary comment to the canonical issue (typically the oldest) linking the others
   - Comment "Duplicate of #N" on the rest, then close them
4. Show the updated issue list after merging

> Always get explicit user approval before closing any issue. Closures are hard to undo.

---

## Phase 3: Validity Evaluation

Evaluate each remaining issue for validity and leave a comment with the reasoning.

### Valid issue criteria

- Reproducible bug or clearly defined feature request
- Sufficient context (reproduction steps, environment, expected behavior)
- Within the project's scope
- Not already implemented or covered by an existing feature

### Invalid issue criteria

- Unclear reproduction steps with no response to follow-up requests
- Out of scope for the project
- Expected behavior incorrectly filed as a bug
- Already implemented or solvable with existing functionality

### Output format per issue

```
Issue #N: [title]
Verdict: valid / invalid
Reason: [2-3 sentence rationale]
Planned comment: [draft comment text]
```

Show the evaluation to the user and allow edits before posting. Once approved:

- **Valid**: post a comment indicating work will begin
- **Invalid**: post a comment explaining why, then close the issue

For comment templates, see `references/comment-templates.md`.

---

## Phase 4: Create Worktrees and Branches

Create a **git worktree** for each valid issue so they can be worked on in parallel
without touching the main branch.

### Branch naming convention

```
issue/{number}-{slugified-title}

Examples:
  issue/42-fix-mqtt-client-reconnect
  issue/87-add-device-enrollment-api
```

### Worktree commands

```bash
# Create branch and attach a worktree
git worktree add ../worktrees/issue-{N} -b issue/{N}-{slug}

# Verify
git worktree list
```

**Claude (MCP-only, no bash)**: if bash is unavailable, guide the user through the
git commands manually. The agent will propose file changes only.

---

## Phase 5: Choose Execution Mode

Before starting sub-agents, **always ask the user** how to run them.

```
N valid issues are ready. How should they be executed?

1. All at once (parallel)
2. One at a time (sequential)
3. In batches of N (specify N)
4. Let me choose (show issue list and select)
```

Behavior by mode:

- **Parallel**: launch all agents simultaneously (requires sub-agent support)
- **Sequential**: complete one issue before starting the next; confirm after each
- **Batches**: run N issues per batch; confirm before starting the next batch
- **Manual select**: user picks which issues to run

For sub-agent configuration details, see `references/subagent-prompt.md`.

---

## Phase 6: Sub-agent Execution

Every sub-agent follows the same protocol regardless of which issue it handles.

### Sub-agent steps

```
1. Write a PLAN
   - Full understanding of the issue
   - List of files to change
   - Implementation strategy (approach, key decisions)
   - Risk assessment and test plan
   - Estimated scope

2. Confirm PLAN with user
   -> If approved, begin implementation
   -> If changes requested, update PLAN and confirm again

3. Implement
   - Work inside the assigned worktree directory
   - Commit message format: "fix(#{number}): {concise description}"
   - Ask the user if any ambiguity arises during implementation

4. Pre-push confirmation  <-- never skip this
   Show the user:
   - Changed files (git diff --stat)
   - Commit message
   - Branch name
   -> Wait for explicit approval ("yes", "push", "confirm", etc.) before pushing

5. Create PR (optional)
   Ask whether to open a pull request after pushing
```

### Context format for sub-agents

```markdown
## Task

Issue #{N}: {title}

## Issue Content

{full issue body}

## Repository Context

- Owner/Repo: {owner}/{repo}
- Working directory: {worktree path}
- Base branch: main (or develop)

## Constraints

1. Write a Plan first and wait for user approval
2. Never push without explicit user confirmation
3. Run the test suite if one exists; report results
4. Keep changes scoped to what is needed to resolve the issue
```

---

## Error Handling

| Situation               | Response                                                            |
| ----------------------- | ------------------------------------------------------------------- |
| No git remote origin    | Ask user to provide owner/repo directly                             |
| GitHub auth failure     | Guide user through re-auth (MCP reconnect or `gh auth login`)       |
| Worktree creation fails | Print error, skip that issue, ask whether to continue               |
| Comment posting fails   | Retry once; if still failing, instruct user to post manually        |
| Sub-agent fails         | Mark issue as failed, ask whether to continue with remaining issues |

---

## Reference Files

- `references/comment-templates.md` — Valid / Invalid / Duplicate comment templates
- `references/subagent-prompt.md` — Sub-agent system prompt and execution patterns
