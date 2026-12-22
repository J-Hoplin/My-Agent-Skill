# Installing the UI/UX workflow

When asked to install this harness for UI/UX work or to set up the full harness, install `ux-improvement-workflow` and its six external skills, then configure [Screenrove MCP](#screenrove-mcp) separately in the requested scope. Installation never creates a product `DESIGN.md`. Skip setup for a review, investigation or unrelated skill installation.

## Skills

1. Check the selected agents’ existing skill directories. Reuse working installs. Preserve local edits and resolve name collisions before replacing anything. Use a project install unless the user wants global access.
2. With Node.js, npm and Python 3 available, run the missing commands below in order. The examples target both Codex and Claude Code. Adjust `-a` for the requested agents. Add `-g` to each command for a global install. Review the source and confirm the intended skill at the CLI prompt.
3. Check each installed `SKILL.md` and its supporting files from each target agent. Follow symlinks. For `ui-ux-pro-max`, verify that `scripts/` and `data/` are directories. Old copies of this harness contained text files with those names. Back up a broken copy outside the discovery path before an authorized replacement.
4. Verify [Google’s `design-md`](https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-utilities/skills/design-md) by source, front matter name and readable `README.md` and `examples/DESIGN.md` alongside `SKILL.md`. Check shared `.agents/skills` and agent-specific paths, including links. The example belongs to the skill and supplies no project facts.
5. Run the smoke check below from the installed `ui-ux-pro-max` directory. Report any missing skill, failed check or unavailable agent. Reload the skill catalog if needed.

```sh
npx skills add J-Hoplin/My-Agent-Skill -a codex claude-code --skill ux-improvement-workflow
npx skills add https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-ux-pro-max -a codex claude-code --skill ui-ux-pro-max
npx skills add https://github.com/softaworks/agent-toolkit/tree/main/skills/design-system-starter -a codex claude-code --skill design-system-starter
npx skills add https://github.com/wshobson/agents/tree/main/plugins/frontend-mobile-development/skills/tailwind-design-system -a codex claude-code --skill tailwind-design-system
npx skills add https://github.com/shadcn/ui/tree/main/skills/shadcn -a codex claude-code --skill shadcn
npx skills add https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines -a codex claude-code --skill web-design-guidelines
npx skills add google-labs-code/stitch-skills --skill design-md -a codex claude-code
```

```sh
python3 scripts/search.py "operations dashboard" --design-system -p "Smoke check"
```

The search should return design recommendations. These commands install agent skills only. They do not install Tailwind or shadcn into a product.

## Screenrove MCP

Follow the [official setup](https://screenrove.com/agents) for each requested client. Skill installation does not register MCP servers.

1. **Inspect first.** From the target project run `codex mcp get screenrove` or `claude mcp get screenrove` as applicable. Check effective scope, enabled status and HTTP endpoint. Reuse a working connection. Authentication pending is an existing registration. Preserve other servers, credentials, permissions and intentional restrictions. Distinguish a confirmed missing entry from a failed lookup. Report conflicts, disabled entries or lookup errors without overwriting settings.
2. **Register only if missing.** Use the matching scope below. If the client or requested scope is unavailable, report the gap. Do not expand the scope or grant project trust.
3. **Let the user complete OAuth** in the client that needs it. On Codex, follow the browser prompt during registration or have the user run `codex mcp login screenrove`. On Claude Code, open a new session and choose `screenrove` in `/mcp` to sign in, or run `claude mcp login screenrove` if supported. Never reset a working login, share tokens between clients or print secrets.
4. **Verify each client separately.** Start a fresh session if needed. Check the `screenrove` entry in `codex mcp list` or `claude mcp get screenrove`. Call `search_screens` with a public query such as “empty list” and generic context, then pass a returned ID as `screenId` to `get_screen_image` with generic context. Confirm the image renders. Report registration, pending authentication and actual search/image results separately. Leave untested steps explicit.

For other requested clients, use their supported Streamable HTTP and OAuth setup for `screenrove` at `https://screenrove.com/mcp` in the same scope. Apply the same checks.

### Codex

For user-wide access only, run `codex mcp add screenrove --url https://screenrove.com/mcp`. For a [trusted project](https://developers.openai.com/codex/mcp/) only, merge this entry into the project's `.codex/config.toml` within authorized edits. Preserve existing tables.

```toml
[mcp_servers.screenrove]
url = "https://screenrove.com/mcp"
```

### Claude Code

For private access in this project use the command below. For user-wide access replace `--scope local` with `--scope user`. Use [shared project scope](https://code.claude.com/docs/en/mcp) (`--scope project` in `.mcp.json`) only when sharing is requested.

```sh
claude mcp add --transport http --scope local screenrove https://screenrove.com/mcp --header "X-Screenrove-Sign-In: 1"
```
