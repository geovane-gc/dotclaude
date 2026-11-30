# dotclaude

Geovane's [Claude Code](https://code.claude.com) setup in one repo. It is a plugin marketplace (`geovane`)
with two plugins, plus curated `~/.claude` dotfiles and a Slack agent:

| Path | What it is |
|---|---|
| `./` (plugin `geovane`) | The personal harness: `/geovane:engage` and its playbooks, the principles it reads, everyday tools, agents and hooks. |
| `plugins/statusline/` (plugin `statusline`) | A status line mod: git state, PR, signed-in account, model and effort, context and usage-limit bars, the running turn and active agents. |
| `config/` | Curated, non-sensitive dotfiles from `~/.claude`: `settings.json`, `CLAUDE.md`, `RTK.md`, `statusline.sh`, an agent and two skills. |
| `agent/` | Hermes, a Slack agent that works on Slack for its owner. |

This repo was `geovane-gc/claude-harness`; `geovane-gc/claude-config` was merged into it with its history.
GitHub redirects the old URLs.

## Install

```
/plugin marketplace add geovane-gc/dotclaude
/plugin install geovane@geovane
/plugin install statusline@geovane
/geovane:setup
```

The repo is private: if the short form fails, add it with the SSH URL
(`/plugin marketplace add git@github.com:geovane-gc/dotclaude.git`).

When you enable the plugin, or later in `/config` on the geovane plugin, set:

| Option | What for | Default |
|---|---|---|
| Repos folder (`workspace`) | The folder with your repos. Runs keep their notes in `<workspace>/.runs/`. | `~/projects` |

`/geovane:setup` checks what this machine is missing and can run any number of times. It checks the repos
folder and the CLIs (`git`, `gh`, `jq`, `python3`, `docker`).

## The harness (`geovane` plugin)

### Engine

**`/geovane:engage <request>`** is the everyday command. Examples:

```
/geovane:engage the CSV export breaks on accented characters, fix it
/geovane:engage PR https://github.com/<owner>/<repo>/pull/750 has comments, resolve them
/geovane:engage review PR 760 before I ask for approval
/geovane:engage merge my approved PRs
/geovane:engage how should we add rate limiting to this API? what are the common patterns and options
```

It picks the playbook, creates one task per step and runs it. The request is kept in
`<workspace>/.runs/<topic>/task.md`. At the end, the answer says what changed and for whom, the proof, the
decisions, the principles used and the cost of the run.

| Playbook | When it applies |
|---|---|
| Bug fix | Something is broken: an error, a stuck flow, red CI on main. Reproduces first. |
| Feature | New behavior. |
| Refactoring | The structure changes and the behavior does not. Pins the behavior with tests first. |
| Discovery | How something could be built, before asking for the change: common patterns, how others do it, the options and their trade-offs. Stops at the recommendation; building is a separate request. |
| PR babysit | An open PR with comments, conflicts or red CI. Watches in the background and fixes until approved. |
| PR review | Review a PR, yours or someone else's, through the lenses of side effects, pattern, scope and companions. |
| Merge and deploy | Merge in the right order and deploy the way the repo does. Production always comes back to you. |
| Harness change | Change a skill, an agent, a hook or a principle. Shows scenarios before applying. |

Before a code playbook, the engine reads the repo's own rules (`CLAUDE.md`, `REVIEW.md`, `.claude/rules/`)
and decides whether another repo (infra, deploy, a shared lib) has to change too.

**`trail`** and **`spec`** are used by the engine: `trail` records decisions and facts in
`.runs/<topic>/trail.md`, and `spec` writes into the repo's `docs/` what the code does not say.

### Tools

| Command | What for |
|---|---|
| `/geovane:how how does auth work in this repo?` | An explanation of a subsystem, written by a coordinator that sends explorers to read the code. |
| `/geovane:architect` | Sketches types and signatures before code, comparing at least two shapes. |
| `/geovane:commit` | Commits, pushes and opens the PR. Picks the branch, one PR per thing. |
| `/geovane:what` | Rewrites the last answer in plain words. |
| `/geovane:catchup` | Where the work stands, what changed and which decision waits for you. |
| `/geovane:recall <topic>` | Rebuilds a topic from past conversations and memories and checks the PRs today. |
| `/geovane:reflect` | Reviews the run: what went well, what was worked around. |

### Agents

| Agent | Role |
|---|---|
| `geovane:engineer` | Writes tests and code in a worktree (`<repo>/.claude/worktrees/`). Red test, then green. Does not commit: the `commit` skill does. |
| `geovane:judge` (+ `judge-finder`, `judge-verifier`) | Judges an artifact against a rubric. Only findings that survive verification are kept. |
| `geovane:cleaner` | Reviews harness text (skill, agent, doc), cutting noise for the reader. |
| `geovane:delegate` | Generic delegate. The caller must name the model (sonnet/opus) and the effort. |

### Hooks

Each hook acts only inside the plugin's agents (`geovane:*`), except `commit-opened-watch`, which acts after
the `geovane:commit` skill. Outside them, your session is left as it is.

- `git-safety`: blocks force push, `rm -r`, `git reset --hard` and other commands that throw work away, and
  names the recoverable path. Also blocks `git commit` from the `engineer`.
- `agent-model-cap`: a `delegate` spawn must name the model and the effort.
- `agent-spawn-check`: refuses at spawn time what would fail inside the agent.
- `agent-wait`: after a background spawn, the caller waits for the answer.
- `commit-opened-watch`: when `/geovane:commit` opens a PR, the session starts watching it.

## The statusline plugin

`plugins/statusline` draws a status line under the prompt. Install it with
`/plugin install statusline@geovane`; `config/settings.json` already enables `statusline@geovane`. It was

## Dotfiles (`config/`)

`config/` is a curated subset of `~/.claude`, not a full backup. Its `.gitignore` is an allowlist: everything
in `config/` is ignored unless it is re-included there, so a new file needs a vetted `!path` line. Never add
credentials, history, transcripts or employer-confidential notes. See [`config/README.md`](config/README.md).

```sh
git clone git@github.com:geovane-gc/dotclaude.git ~/dotclaude
ln -sf ~/dotclaude/config/settings.json ~/.claude/settings.json
ln -sf ~/dotclaude/config/CLAUDE.md     ~/.claude/CLAUDE.md
ln -sf ~/dotclaude/config/RTK.md        ~/.claude/RTK.md
cp -R  ~/dotclaude/config/agents/*      ~/.claude/agents/
cp -R  ~/dotclaude/config/skills/*      ~/.claude/skills/
```

## Hermes, the Slack agent

Hermes 🪽 works on Slack on your behalf: it triages what reaches you, answers what it confirmed at the source
and asks you the rest in a private channel, reads Linear cards and, when you say so, opens or updates them,
looks after your PRs, reviews the PRs where your review is requested, and sends the daily review and the
Datadog findings. It runs from its own folder, outside the plugin, under `launchd`. The Slack workspace,
GitHub organizations, channels and services come from the install's config.

```
bash agent/install.sh
```

The [`agent/`](agent/README.md) folder explains what it does, how to install it and how to update it. To
change the agent in a session, use the `geovane:agent-evolve` skill.

## Changes

To change something, edit this repo and update the marketplace (`/plugin marketplace update geovane`). An
edit made directly in the plugin cache is lost on the next update.
