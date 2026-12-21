# Installing the UI/UX workflow

When asked to install this harness for UI/UX work or to set up the full harness, install `ux-improvement-workflow` and its five external skills in the requested scope. A request for a single unrelated skill does not include this setup.

1. Check the selected agents’ existing skill directories. Reuse working installs. Preserve local edits and resolve name collisions before replacing anything. Use a project install unless the user wants global access.
2. With Node.js, npm and Python 3 available, run the missing commands below in order. The examples target both Codex and Claude Code. Adjust `-a` for the requested agents. Add `-g` to each command for a global install. Review the source and confirm the intended skill at the CLI prompt.
3. Check each installed `SKILL.md` and its supporting files from each target agent. Follow symlinks. For `ui-ux-pro-max`, verify that `scripts/` and `data/` are directories. Old copies of this harness contained text files with those names. Back up a broken copy outside the discovery path before an authorized replacement.
4. Run the smoke check below from the installed `ui-ux-pro-max` directory. Report any missing skill, failed check or unavailable agent. Reload the skill catalog if needed.

```sh
npx skills add J-Hoplin/My-Agent-Skill -a codex claude-code --skill ux-improvement-workflow
npx skills add https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-ux-pro-max -a codex claude-code --skill ui-ux-pro-max
npx skills add https://github.com/softaworks/agent-toolkit/tree/main/skills/design-system-starter -a codex claude-code --skill design-system-starter
npx skills add https://github.com/wshobson/agents/tree/main/plugins/frontend-mobile-development/skills/tailwind-design-system -a codex claude-code --skill tailwind-design-system
npx skills add https://github.com/shadcn/ui/tree/main/skills/shadcn -a codex claude-code --skill shadcn
npx skills add https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines -a codex claude-code --skill web-design-guidelines
```

```sh
python3 scripts/search.py "operations dashboard" --design-system -p "Smoke check"
```

The search should return design recommendations. These commands install agent skills only. They do not install Tailwind or shadcn into a product.
