# config

Curated, non-sensitive subset of my [Claude Code](https://code.claude.com) setup (`~/.claude`). It used to be
its own repo, `geovane-gc/claude-config`, and now lives in `config/` of
[geovane-gc/dotclaude](https://github.com/geovane-gc/dotclaude), with its history.

This is **not** a full backup. It contains only files that are safe to keep in version
control — no credentials, no prompt history, no transcripts, no employer-confidential
infrastructure notes. See `config/.gitignore` for the full allowlist and the list of what is
deliberately excluded: everything in `config/` is ignored unless that file re-includes it.

## Contents

| Path | What it is |
| --- | --- |
| `settings.json` | Global Claude Code settings (sanitized — machine/org-specific `autoMode` context removed). Enables the `statusline@geovane` plugin from this repo's marketplace |
| `statusline.sh` | Legacy `statusLine` script (branch · model · context bar · 5h/7d usage), superseded by the `statusline@geovane` plugin |
| `CLAUDE.md` / `RTK.md` | Global instruction files |
| `agents/code-simplifier.md` | Custom subagent: post-hoc code simplification pass |
| `skills/smart-commit/` | Group changes into conventional commits, push, optionally open a PR |
| `skills/linear-notion-sync/` | One-way sync of Linear issues into a Notion database |

The status line plugin lives at the repo root, in `plugins/statusline/`.

## Install

```sh
# back up your current setup first
cp -R ~/.claude ~/.claude.bak 2>/dev/null || true
git clone git@github.com:geovane-gc/dotclaude.git ~/dotclaude

# symlink or copy the pieces you want
ln -sf ~/dotclaude/config/settings.json   ~/.claude/settings.json
ln -sf ~/dotclaude/config/statusline.sh   ~/.claude/statusline.sh
ln -sf ~/dotclaude/config/CLAUDE.md       ~/.claude/CLAUDE.md
ln -sf ~/dotclaude/config/RTK.md          ~/.claude/RTK.md
cp -R  ~/dotclaude/config/agents/*        ~/.claude/agents/
cp -R  ~/dotclaude/config/skills/*        ~/.claude/skills/
chmod +x ~/.claude/statusline.sh
```

### Status line plugin

The repo is a plugin marketplace (`geovane`). In any profile:

```sh
claude plugin marketplace add geovane-gc/dotclaude
claude plugin install statusline@geovane --scope user
```

`settings.json` already lists the marketplace under `extraKnownMarketplaces` and enables `statusline@geovane`.

`statusline.sh` needs [`jq`](https://jqlang.org/). The 5h/7d usage segment only renders
for Claude.ai Pro/Max accounts, after the first API response of a session.

The `rtk hook` in `settings.json` refers to a personal CLI proxy and is a no-op if `rtk`
isn't installed — remove that `hooks` block if you don't use it.
