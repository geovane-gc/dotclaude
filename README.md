# dotclaude

Geovane's [Claude Code](https://code.claude.com) setup in one repo. It is a plugin marketplace (`geovane`) with the
harness plugin, plus curated `~/.claude` dotfiles and a Slack agent.

| Path | What it is |
|---|---|
| `./` (plugin `geovane`) | The harness: `/geovane:engage` and its 26 playbooks, 32 principles, the situational skills, agents and hooks. Built on [pstack](https://github.com/cursor/plugins/tree/main/pstack). |
| `config/` | Curated, non-sensitive dotfiles from `~/.claude`: `settings.json`, `CLAUDE.md`, `RTK.md`, `statusline.sh`, an agent and two skills. |
| `agent/` | Hermes, a Slack agent that works on Slack for its owner. |
| `docs/` | The guide (from pstack) and the Claude Code adapter for the Cursor names pstack's skills use. |

This repo was `geovane-gc/claude-harness`; `geovane-gc/claude-config` was merged into it with its history. GitHub
redirects the old URLs.

## Status

**Functional but incomplete.** The plugin, the `config/` dotfiles and Hermes are in use; the known gaps:

- Hermes (`agent/`) needs macOS: it runs under `launchd` and keeps its secrets in the Keychain.
- pstack's Cursor-only features (Automations, cloud agents, Bugbot setup) are not ported; the engage steps that need
  them are skipped (see [`docs/harness/claude-code.md`](docs/harness/claude-code.md)).
- pstack's TypeScript scripts (`watch-pr`, `statechart`) need [`bun`](https://bun.sh).
- The statusline moved to a private plugin; `config/statusline.sh` is the legacy script and `config/settings.json`
  points at a marketplace that is not public.

## Install

```
/plugin marketplace add geovane-gc/dotclaude
/plugin install geovane@geovane
/geovane:setup
/geovane:setup-models
```

Claude Code leaves auto-update off for
third-party marketplaces: run `/plugin marketplace update geovane` to pull a change, or turn auto-update on in the
`/plugin` marketplaces tab.

When you enable the plugin, or later in `/config` on the geovane plugin, set:

| Option | What for | Default |
|---|---|---|
| Repos folder (`workspace`) | The folder with your repos. Runs keep their notes in `<workspace>/.runs/`. | `~/projects` |

`/geovane:setup` checks what this machine is missing (the repos folder and `git`, `gh`, `jq`, `python3`, `docker`)
and can run any number of times. `/geovane:setup-models` picks the model and effort per role and writes
`~/.claude/rules/geovane-models.md`; without it every role keeps its default. pstack's TypeScript scripts
(`watch-pr` for stack landings, `statechart`) need [`bun`](https://bun.sh).

## The harness (`geovane` plugin)

### `/geovane:engage`

The everyday command, pstack's `poteto-mode` under this harness's name and rules:

```
/geovane:engage the CSV export breaks on accented characters, fix it
/geovane:engage PR https://github.com/<owner>/<repo>/pull/750 has comments, resolve them
/geovane:engage review PR 760 before I ask for approval
/geovane:engage merge my approved PRs
/geovane:engage how should we add rate limiting to this API? what are the common patterns and options
/geovane:engage I'm going to bed. land the stack even if CI flakes
```

It restates the goal, picks a playbook, creates one task per step and runs it, spawning `geovane:delegate` and
`geovane:engineer` subagents. Before a code playbook it writes the request to `<workspace>/.runs/<topic>/task.md`,
reads the repo's own rules (`CLAUDE.md`, `REVIEW.md`, `.claude/rules/`) and decides whether another repo (infra,
deploy, a shared lib) has to change too. The **trail** skill keeps the run's decisions, facts, problems and skips in
`.runs/<topic>/trail.md`. The reply says what changed and for whom, the proof, the decisions, the principles used and
the cost of the run. Production deploys, live-data writes, force pushes to shared branches and messages to customers
always come back to you.

| Playbook | When it applies |
|---|---|
| Investigation | A read-only question: how does X work, why was Y built this way. |
| Discovery | How something could be built, before asking for it: patterns, prior art, options and trade-offs. Stops at the recommendation. |
| Bug fix | Something is broken. Reproduces first, binary-searches the cause, the failing test before the fix. |
| Perf issue, Hillclimb | A measured slowness, or one metric pushed against a target. |
| Runtime forensics, Trace forensics | A live symptom, or a captured profile, to diagnose. |
| Feature | New behavior, built from a named data shape. |
| Refactoring | The structure changes and the behavior does not, pinned by tests first. |
| Prototype, Visual parity | A throwaway sketch to settle a design; pixel-exact UI equivalence. |
| Authoring a skill, Harness change, Eval | A skill outside the plugin; a change to the harness itself, shown as scenarios first; a blinded test of a skill change. |
| Opening a PR | A ready PR through the **commit** skill. Ends every code playbook. |
| Babysit | An open PR with comments, conflicts or red CI. Watches in the background and fixes until approved. |
| PR review | Review a PR through the lenses of side effects, pattern, scope and companions. |
| Merge and deploy | Merge in the right order and deploy the way the repo does. |
| Shipping, Autopilot-full, Autopilot-stack | Land a verified stack; run a queue of PRs to merged, or to verified. |
| Autonomous run, Session pickup, Pause safely, Multi-phase plan, Worktree cleanup | Long runs, resuming, pausing, planning and disk cleanup. |

### Skills

| Skill | What for |
|---|---|
| `/geovane:engage-help` | Which skill, playbook or principle fits, and a prompt to send. |
| `/geovane:how`, `/geovane:why`, `/geovane:teach` | How a subsystem works (a coordinator sends explorers), why it is shaped so (from the record), or both, plainly. |
| `/geovane:recall <topic>` | Rebuilds a topic from past conversations, memories and the shared record, and checks the PRs today. |
| `/geovane:catchup`, `/geovane:catchup-video` | Where this conversation's work stands and the decisions waiting on you, one at a time. |
| `/geovane:what` | The last answer again in plain words. |
| `/geovane:architect`, `/geovane:arena`, `/geovane:swarm`, `/geovane:interrogate`, `/geovane:blast-radius` | Shape before code, parallel attempts, parallel slices, adversarial review, what a small diff could break. |
| `/geovane:commit` | Commits, pushes and opens the PR. Picks the branch, one PR per thing. |
| `/geovane:tdd`, `/geovane:no-comments`, `/geovane:unslop`, `/geovane:technical-writing`, `/geovane:writing-for-agents`, `/geovane:typescript-best-practices` | Test first, strip comments, clean prose, write docs, write docs for agents, TypeScript rules. |
| `/geovane:benchmark-checklist`, `/geovane:show-me-your-work`, `/geovane:figure-it-out` | Vet a number, keep a decision log, design a playbook for a task none fits. |
| `/geovane:create-verification-skill`, `/geovane:maintain-verification-skill`, `/geovane:create-formal-verification-skill`, `/geovane:maintain-formal-verification-skill`, `/geovane:statechart` | Give agents a way to drive the app, or formally check a property, and keep it in sync. |
| `/geovane:reflect`, `/geovane:correct`, `/geovane:automate-me` | Review a run, stop repeated mistakes, draft a personal mode skill. |
| `/geovane:in-your-own-words`, `/geovane:sharpen`, `/geovane:reframe`, `/geovane:make-bot-ui` | Play back the goal, deepen a prompt, find the expert terms, a page that wakes a bot. |
| `/geovane:setup`, `/geovane:setup-models` | Machine check; model per role. |
| `spec`, `trail`, `agent-evolve` | Used by runs: write a repo's `docs/`, keep run notes, change Hermes. |

The 32 `principle-*` skills are the rules engage cites: pstack's 24 plus this harness's cost-aware, keep-to-the-card,
follow-the-existing-pattern, one-name-per-concept, record-before-side-effect, size-by-consequence, what-not-how and
concept-not-case. [`skills/engage/SKILL.md`](skills/engage/SKILL.md) indexes them.

### Agents

| Agent | Role |
|---|---|
| `geovane:engineer` | Writes tests and code in a worktree (`<repo>/.claude/worktrees/`). Red test, then green. Does not commit: the `commit` skill does. |
| `geovane:delegate` | Generic delegate, and pstack's `poteto-agent`. The caller names the model (sonnet/opus) and the effort (medium/high). |
| `geovane:judge` (+ `judge-finder`, `judge-verifier`) | Judges an artifact against a rubric. Only findings that survive verification are kept. |
| `geovane:cleaner` | Reviews harness text (skill, agent, doc), cutting noise for the reader. |
| `geovane:comment-sicko` | pstack's read-only comment reviewer, run by `no-comments`. |

### Hooks

Each hook acts only inside the plugin's agents (`geovane:*`), except `commit-opened-watch`, which acts after the
`geovane:commit` skill. Outside them, your session is left as it is.

- `git-safety`: blocks force push, `rm -r`, `git reset --hard` and other commands that throw work away, and names the
  recoverable path. Also blocks `git commit` from the `engineer`.
- `agent-model-cap`: a `delegate` spawn must name the model and the effort, within sonnet/opus and medium/high; the
  other agents keep their own. A spawn without `run_in_background` runs in the foreground.
- `agent-spawn-check`: refuses at spawn time what would fail inside the agent.
- `agent-wait`: after a background spawn, the caller waits for the answer.
- `commit-opened-watch`: when `/geovane:commit` opens a PR, the session starts babysitting it.

## Dotfiles (`config/`)

`config/` is a curated subset of `~/.claude`, not a full backup. Its `.gitignore` is an allowlist: everything in
`config/` is ignored unless it is re-included there, so a new file needs a vetted `!path` line. Never add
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

Hermes 🪽 works on Slack on your behalf: it triages what reaches you, answers what it confirmed at the source and
asks you the rest in a private channel, reads Linear cards and, when you say so, opens or updates them, looks after
your PRs, reviews the PRs where your review is requested, and sends the daily review and the Datadog findings. It runs
from its own folder, outside the plugin, under `launchd`, and follows the engage playbooks when it builds.

```
bash agent/install.sh
```

The [`agent/`](agent/README.md) folder explains what it does, how to install it and how to update it. To change the
agent in a session, use the `geovane:agent-evolve` skill.

## Changing the harness

Edit this repo, run `python3 scripts/check-plugin.py` (plugin paths, relative links, JSON, frontmatter, the principle
index, `bash -n`, Python), open a PR, and update the marketplace (`/plugin marketplace update geovane`). An edit made
directly in the plugin cache is lost on the next update. Inside a session, `/geovane:engage` routes harness edits to
its Harness change playbook.

## Credits and license

Most of the harness's skills, the playbooks, `docs/guide/` and the adapter come from
[pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan ([@poteto](https://x.com/poteto)), used
under the MIT License: see [`NOTICE.md`](NOTICE.md) for what was ported and changed, and
[`LICENSES/pstack-MIT.txt`](LICENSES/pstack-MIT.txt) for the license text.
