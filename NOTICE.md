# Notice

This repo contains material ported from **pstack** by Lauren Tan
(<https://github.com/cursor/plugins/tree/main/pstack>, commit `4d5593e`, 2026-11-28), used under the MIT License. The
full license text is in [`LICENSES/pstack-MIT.txt`](LICENSES/pstack-MIT.txt).

Ported, and in places changed for Claude Code and this harness:

- `skills/engage/` from pstack's `skills/poteto-mode/` (renamed; `SKILL.md`, `worker.md`, the playbooks, `scripts/watch-pr/`, `scripts/bootstrap.ts`, `scripts/worktree-audit.sh`, `references/bugbot-triage.md`), merged with this harness's own engage skill.
- The skills `arena`, `automate-me`, `benchmark-checklist`, `blast-radius`, `catchup-video` (pstack's `ketchup-video`), `correct`, `create-formal-verification-skill`, `create-verification-skill`, `engage-help` (pstack's `poteto-help`), `figure-it-out`, `in-your-own-words`, `interrogate`, `maintain-formal-verification-skill`, `maintain-verification-skill`, `make-bot-ui`, `no-comments`, `reframe`, `setup-models` (pstack's `setup-pstack`), `sharpen`, `show-me-your-work`, `statechart`, `swarm`, `tdd`, `teach`, `technical-writing`, `typescript-best-practices`, `unslop`, `why`, and every `principle-*` skill whose name pstack also uses.
- `agents/comment-sicko.md`; `agents/delegate.md` plays pstack's `poteto-agent`.
- `docs/guide/` and `docs/harness/claude-code.md`.

`skills/writing-for-agents/` is vendored unchanged from **mattpocock/skills** by Matt Pocock
(<https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents>, commit `3e16bfa`), used under
the MIT License. The full license text is in [`LICENSES/mattpocock-skills-MIT.txt`](LICENSES/mattpocock-skills-MIT.txt).

The skills `architect`, `how`, `recall`, `reflect`, `catchup` and `what` started from earlier pstack versions of
`architect`, `how`, `recall`, `reflect`, `ketchup` and `bro`.

Everything else (the hooks, the agents `engineer`, `judge*`, `cleaner` and `delegate`, the skills `commit`, `trail`,
`spec`, `setup`, `agent-evolve`, the Discovery, PR review, Merge and deploy and Harness change playbooks, `agent/`,
and `config/`) is this repo's own.
