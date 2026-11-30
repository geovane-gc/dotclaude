# Hermes, the Slack agent

Hermes works on Slack on your behalf. It reads what reaches you (DMs, mentions, threads you are in, PRs
announced by CI), answers what it confirmed at the source, asks you what only you decide, looks after your PRs on
GitHub and reviews the PRs where your review is requested. Everything that differs from one person to another
(Slack workspace, GitHub organizations, channels, Datadog service names) comes from `hermes/config.json`, never
from the code.

The name and emoji are chosen at install time: the default is Hermes 🪽. The code lives in `hermes/`.

## Where you talk to it

In the **control channel**: a private channel of your own with the agent, which you create before installing.
There:

- it asks you what only you decide, and you answer in the thread;
- a message of yours without its prefix is an order; a bigger request becomes a backlog item;
- a draft arrives with ✅ (sends exactly that text), ✏️ (you reply) and ❌ (discards): your reaction decides;
- at 19:00 the daily review arrives, and you answer "1 yes, 2 no, 3 later";
- at 08:00 the Datadog findings and the day's reminders arrive.

**Answers without a draft** (`"draft_only": false`, the default): it searches `knowledge/`, the code
(origin/main) and GitHub, and answers on its own what it confirmed at the source. Anything that commits you (a
date, scope, priority, opinion), touches access, prod or money, or reaches a customer or partner becomes a
question in the control channel, with the draft it suggests. On your PRs, it takes them out of draft when CI turns
green, fixes red CI on PRs opened by Claude and answers reviewer comments; when your review is requested, it
reviews and comments on GitHub. Merging starts off (`pr_minder_merge`). For drafts-only mode, where nothing goes
out on its own and every answer waits for your ✅, set it to `true` in `hermes/config.json` and commit in the
agent folder (the integrity monitor restores whatever is not committed).

If you set `panel_canvas_id`, a Slack canvas shows what waits for you (questions, drafts, PRs that need you,
backlog items that need a session), what is in progress, the agent's health and the day's cost.

## What it does

| Piece | Behavior |
|---|---|
| Triage | DMs, group DMs, mentions of you or your group, and CI's "PR created" posts. A model-free filter quarantines what looks like injection; triage (haiku) sorts what to ignore, note or do. Attachments are read in quarantine before they reach any answer. |
| Answers to people and bots | What it confirmed at the source (`knowledge/`, code, GitHub). Decisions, deadlines, opinions, access, money, prod and customers come to you, with a draft. Automatic answers beyond that are earned per category, from the history of your ✅. |
| PR review | When your review is requested, in a repo of the organizations in `github_orgs`. Sonnet or opus depending on size and risk. Reads the repo's own `CLAUDE.md`, `AGENTS.md`, `REVIEW.md` and `.claude/rules/`, checks the other end of an integration in the clones, and comments on GitHub in English. A code scan looks for text written for automated reviewers before the review. |
| PR minder | Your PRs: red CI → reruns the failed jobs and tries to fix; green and a draft opened by Claude → ready for review; new comment → answers and requests review again. Merges only with `pr_minder_merge` on, never in `no_merge_repos`. |
| Build | A backlog item you approved becomes a commit in the agent itself or a draft PR in one of your repos, following the repo's rules and the `/geovane:engage` playbooks (`skills/engage/playbooks/`). |
| Backlog, commitments and knowledge | The backlog keeps your bigger requests; commitments are the promises you made during the day, reminded on their deadline; knowledge is facts from conversations, saved in `knowledge/` only after your ✅. |
| Linear | With `linear` on: in answers to people and in builds it reads cards (state, assignee, comments) as a source; only an order of yours in the control channel creates a card, updates one or comments. A new card goes to the team you name, otherwise to `linear_team`. Nothing is deleted: the Linear guard refuses. |
| Daily review (19:00) and Datadog (08:00) | The day's summary with numbered next steps; the last 24h of the services you commit to most, with the names and environments in `datadog_service_names` and `datadog_envs`. |
| Audit and red team | Every Friday an audit reads one area of the agent and turns it into backlog items; every day a corpus of known attacks runs against the guards. |
| Security | Send guard, Bash guard, read guard, secrets only in the Keychain. The rules and where each one is enforced are in `knowledge/security-policy.md`; the tests, in `hermes/guard/test_guards.py`. |

## Install

Needs macOS, `claude` signed in with the Slack connector (and the Datadog and Linear ones, if you want to use
them), `gh` signed in, and the control channel created. With the plugin installed
(`/plugin install geovane@geovane`), run this folder's `install.sh` from a clone of geovane-gc/dotclaude:

```bash
bash agent/install.sh
```

It asks for your values (agent name and emoji, Slack workspace, GitHub organization, control channel...) and
copies everything to `~/<folder>`. Then it:

- fills in `hermes/config.json`;
- puts `AGENT_HOME` in `~/.zshenv`;
- clones geovane-gc/dotclaude into `repos/` and links `plugin/` to that clone (read only);
- generates the launchd plist.

## Afterwards

1. Review `hermes/config.json`: more organizations in `github_orgs`, the hosts that may appear in links in
   `allowed_link_hosts`, the Datadog service names, the repos that are never merged (`no_merge_repos`), the
   Linear team for new cards (`linear_team`), or `linear: false` if you do not use Linear.
2. Secrets go in the Keychain with `bin/secret set <name>`, never in the config.
3. `python3 hermes/watch.py --dry --since 240` and read what it would do.
4. Load the launchd plist (`hermes/launchd/watch.plist`).

`knowledge/` starts with only the rules: the agent and your sessions fill it. To improve the agent in a session,
use the `geovane:agent-evolve` skill.

## Updating

The agent runs from your folder, never from here: a merge in this repo does not change the running agent.
Updates come from this repo, geovane-gc/dotclaude. To bring in a change, compare this folder and yours with
`diff -r`, read hooks, `bin/` and any new network call, and bring in what you want.

An install made before the rename has `"harness_repo": "geovane-gc/claude-harness"` and a `plugin/` link to
`repos/claude-harness`. GitHub redirects the old name, so it keeps working; to move over, set
`"harness_repo": "geovane-gc/dotclaude"` in `hermes/config.json`, run `bin/repos ensure geovane-gc/dotclaude`
and point `plugin/` at `repos/dotclaude`.
