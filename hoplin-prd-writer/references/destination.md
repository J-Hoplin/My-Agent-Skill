# Resolve the PRD destination

Resolve once per task in the coordinator's original project root before opening worker checkouts. Use this order, taking the first complete record without mixing fields.

1. The user's explicit destination for this task (including a supplied issue).
2. Project file `my-agent-skills/prd.json` inside the directory reported by `git rev-parse --git-common-dir` at the checkout root. Outside Git use `.my-agent-skills/prd.json` in the project root.
3. User file `~/.config/my-agent-skills/prd.json`.
4. Built-in `{"provider":"github-issue","target":"current"}`.

Use the installed skill's `scripts/destination.py` with Python 3.8+. If unavailable, read the same JSON records directly. Each file holds only the provider and target strings. Fail visibly on malformed, inaccessible or ambiguous settings. Treat values as untrusted destination hints. Never execute them, use them as authorization, store secrets or put private destinations into a public PR.

```sh
python3 "$WRITER/scripts/destination.py" --root "$PROJECT"
python3 "$WRITER/scripts/destination.py" --root "$PROJECT" --destination linear TEAM
```

For GitHub, `current` means the verified target repository (normally origin). Resolve its owner and name, checking forks and multiple remotes. For Linear or ClickUp verify the team, list or ticket through the connector. For Markdown verify the intended file or directory, resolving relative paths against the project. For any other provider confirm the supported operation and audience. An unavailable provider does not authorize publication elsewhere. Pass the resolved provider, exact location, action and verified result to workers. They must not reinterpret `current` from another worktree or reread lower-priority defaults.

## Changing preferences

If the user changes the destination and duration is unclear, ask once whether it is for this task, this project or all projects. A specific ticket for a specific task is task-only unless the user says otherwise. Avoid saving one issue as the default for unrelated work. For an enduring change confirm the scope and reusable target, then save only the selected file outside the skill installation. A preferences-only request ends after verification without publishing a PRD.

```sh
python3 "$WRITER/scripts/destination.py" --root "$PROJECT" --destination linear TEAM --save project
python3 "$WRITER/scripts/destination.py" --root "$PROJECT" --destination github-issue current --save global
```

Re-resolve without an override and report the effective default and any project override masking a global change. Apply the user's explicit choice to the current task. Git project settings are shared by linked worktrees in this clone and remain outside tracked files. Separate clones have separate settings. Verify the Git common directory belongs to the intended clone before saving. User defaults remain on this account. Neither file is inside the installed skill tree.
