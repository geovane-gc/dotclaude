# claude-config

Curated, non-sensitive subset of my [Claude Code](https://code.claude.com) setup (`~/.claude`).

This is **not** a full backup. It contains only files that are safe to keep in version
control — no credentials, no prompt history, no transcripts, no employer-confidential
infrastructure notes. See `.gitignore` for the full allowlist and the list of what is
deliberately excluded.

## Contents

| Path | What it is |
| --- | --- |
| `settings.json` | Global Claude Code settings (sanitized — machine/org-specific `autoMode` context removed). Enables the `statusline@geovane` plugin from this repo's marketplace |
| `statusline.sh` | Legacy `statusLine` script (branch · model · context bar · 5h/7d usage), superseded by the `statusline@geovane` plugin |
| `CLAUDE.md` / `RTK.md` | Global instruction files |
| `agents/code-simplifier.md` | Custom subagent: post-hoc code simplification pass |
| `skills/smart-commit/` | Group changes into conventional commits, push, optionally open a PR |
| `skills/linear-notion-sync/` | One-way sync of Linear issues into a Notion database |
| `plugins/statusline/` | Status line mod (plugin): git state, PR, signed-in account, model/effort, context + usage-limit bars, running turn, agents. |

## Install

```sh
# back up your current setup first
mv ~/.claude ~/.claude.bak 2>/dev/null || true
git clone git@github.com:geovane-gc/claude-config.git ~/.claude-config

# symlink or copy the pieces you want
ln -sf ~/.claude-config/settings.json   ~/.claude/settings.json
ln -sf ~/.claude-config/statusline.sh   ~/.claude/statusline.sh
cp -R  ~/.claude-config/agents/*        ~/.claude/agents/
cp -R  ~/.claude-config/skills/*        ~/.claude/skills/
chmod +x ~/.claude/statusline.sh
```

### Status line plugin

The repo is also a plugin marketplace (`geovane`). In any profile:

```sh
claude plugin marketplace add geovane-gc/claude-config
claude plugin install statusline@geovane --scope user
```

`statusline.sh` needs [`jq`](https://jqlang.org/). The 5h/7d usage segment only renders
for Claude.ai Pro/Max accounts, after the first API response of a session.

The `rtk hook` in `settings.json` refers to a personal CLI proxy and is a no-op if `rtk`
isn't installed — remove that `hooks` block if you don't use it.
