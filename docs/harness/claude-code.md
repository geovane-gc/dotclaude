# Cursor names in Claude Code

Most skills of the geovane plugin come from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren
Tan, which is written for Cursor. This file is adapted from pstack's own Claude Code adapter. Read it once per session,
then map each Cursor name in a skill with the tables below. `<plugin>` means this plugin's root,
`${CLAUDE_PLUGIN_ROOT}`, the folder that holds `skills/`, `agents/` and `docs/`. If a Cursor field has no row, drop it
and say so. Never pass a field or value the tool schema rejects.

## Names

| pstack | geovane |
| --- | --- |
| `poteto-mode`, `/poteto-mode` | `engage`, `/geovane:engage` |
| `poteto-agent` | `geovane:delegate` |
| `comment-sicko` | `geovane:comment-sicko` |
| `poteto-help`, `setup-pstack`, `ketchup`, `ketchup-video`, `bro` | `engage-help`, `setup-models`, `catchup`, `catchup-video`, `what` |
| `pstack-models.mdc` | `~/.claude/rules/geovane-models.md`. See Models. |

## Tools

| Cursor | Claude Code |
| --- | --- |
| `Task` | `Agent` |
| `AskQuestion` | `AskUserQuestion`. In `-p` mode it is absent, so ask in plain text. |
| Open a todolist, or copy steps into the todolist tool | `TaskCreate` and `TaskUpdate` (load them with `ToolSearch` `select:TaskCreate,TaskUpdate`), or `TodoWrite` if the session offers it. Otherwise keep the list in your reply and update it at each phase. |
| Run another skill (`/name` or "the **name** skill") | `Read` `<plugin>/skills/<name>/SKILL.md` and follow it. The `Skill` tool refuses a skill whose frontmatter has `disable-model-invocation: true`. When you tell the user to type it, write `/geovane:<name>`. |
| `Grep`, `Glob` | `Bash` with `rg` when the session has no `Grep` or `Glob`. |
| Cursor's `/loop` | A background `Bash` call (`run_in_background`) that sleeps or watches and wakes you when it ends, such as `scripts/watch-pr.sh` in the engage skill, or `ScheduleWakeup` when the session offers it. |

## Subagent fields

| Cursor | Claude Code |
| --- | --- |
| `subagent_type: generalPurpose` | `subagent_type: "geovane:delegate"`, with `model` and `effort`. The `agent-model-cap` hook refuses a `geovane:delegate` spawn without them. |
| `subagent_type: "delegate"` (pstack's `poteto-agent`) | `subagent_type: "geovane:delegate"`, with `model` and `effort` mapped with the Models table. |
| `readonly: true` | `geovane:delegate` with "do not edit files" in the brief, and you check `git status` afterward. |
| `readonly: false` | `geovane:delegate`. It keeps the session's MCP servers. |
| `environment: "cloud"` | A worktree of its own: `isolation: "worktree"` on `geovane:delegate`, never on `geovane:engineer`, which opens its own with `skills/engage/scripts/worktree.sh` (the `agent-spawn-check` hook refuses it). Name the branch or commit the worker checks out. |
| `environment: "local"` | Omit. |
| `cloud_base_branch: <b>` | Tell the worker to check out `<b>` first. |
| `run_in_background: true` | Pass it only when you have other work to do while the agent runs. A plugin spawn without it runs in the foreground (the `agent-model-cap` hook sets it), and after a background spawn the `agent-wait` hook tells you to wait for the result. |
| `resume` | Spawn a new agent and paste the earlier result into its brief. |
| `file_attachments` | List the paths in the brief. |

## Models

| Cursor | Claude Code |
| --- | --- |
| `claude-<family>-<version>-<effort>[-fast]`, such as `claude-opus-5-5-xhigh-fast` | `model: "opus"` and `effort: "xhigh"`, then bounded as the next row says. Drop `-fast`. |
| Any model or effort on a `geovane:delegate` spawn | The `agent-model-cap` hook allows only `sonnet` or `opus` at `medium` or `high`. Map `xhigh` and `max` to `high`, `low` to `medium`, `fable` to `opus` and `haiku` to `sonnet`. Every other plugin agent (`geovane:engineer`, `geovane:judge`, `geovane:cleaner` and the rest) takes the model and effort of its own file, and the hook refuses a spawn that passes either. |
| A `gemini-*`, `gpt-*`, `grok-*` or other non-Claude slug | `model: "sonnet"` at the slug's effort, bounded as above, so a panel keeps a second family. Say so. |
| `auto` or `inherit-parent` | Pass the session's model on `geovane:delegate`. |
| `~/.cursor/rules/pstack-models.mdc` | `~/.claude/rules/geovane-models.md`, written by `setup-models`. Claude Code loads it into every new session, so its role lines are already in context. If they are not, read the file. If the file or the role's line is missing, use the skill's default. |
| A role value `<model> <effort>`, such as `opus high` | `model: "opus"` and `effort: "high"`. |
| "A judge from a vendor other than the parent's" | Every model here is Claude, so read it as "a family other than the parent's": `sonnet` when the parent runs on `opus`, `opus` otherwise. |

## Paths

| Cursor | Claude Code |
| --- | --- |
| `.cursor/skills/`, `~/.cursor/skills/` | `.claude/skills/`, `~/.claude/skills/` |
| `~/.cursor/plugins/`, `.cursor-plugin/plugin.json` | `~/.claude/plugins/`, `.claude-plugin/plugin.json` |
| `.cursor/rules/*.mdc`, always-applied rules | `CLAUDE.md`, or `AGENTS.md` when no `CLAUDE.md` exists. Claude Code never reads `.mdc` files. The model rule is the exception. See Models. |
| `https://github.com/cursor/plugins/blob/main/pstack/<path>` | `<plugin>/<path>` when that file exists. Read the local copy. Give the user the pstack URL only for a file this plugin does not ship. |
| Transcripts in `~/.cursor/projects/<slug>/agent-transcripts/` | `~/.claude/projects/<slug>/<session>.jsonl`. The slug is the workspace path with each `/` and `.` changed to `-`, so `/Users/you/proj` is `-Users-you-proj`. The newest `.jsonl` directly in that folder is the current session, `$CLAUDE_CODE_SESSION_ID`. Its `<session>/subagents/` folder holds subagent transcripts. Read only this workspace's folder unless the skill says otherwise. |
| Notes and run state | `${user_config.workspace}/.runs/<task id or subject>/`, the run folder. The **trail** skill writes its notes there. |

## Skills from other Cursor plugins

| Cursor | Claude Code |
| --- | --- |
| `/deslop` from `cursor-team-kit` | The `code-simplifier` agent when `~/.claude/agents/code-simplifier.md` exists (this repo ships it in `config/agents/`). Otherwise remove narrating comments, unsupported guards, dead compatibility paths and unrelated edits yourself. |
| `control-cli`, `control-ui` from `cursor-team-kit` | Drive the real surface yourself: `skills/engage/references/e2e-local.md` for a service, the browser tools for a web page, the CLI itself for a CLI. A project `verify-*` skill wins when the project has one. |
| `/create-skill` (Cursor built-in) | The **Authoring a skill** playbook's own steps and the `geovane:cleaner` agent. |

## Cursor-only features

Claude Code has no Cursor Automations, Bugbot, Cursor cloud agents, or built-in PR tool. When a step needs one, put one
line in your reply, `Skipped in Claude Code: <step>. <reason>.`, then go on to the next step. Do not stop, ask, or
retry. When a later step needs what the skipped step made, such as a URL or a key, leave a placeholder and name it in
the line.

| Cursor | Claude Code |
| --- | --- |
| Cursor Automations: routines, `update_state` routine calls, `api2.cursor.sh/automations` webhooks, routine wakes, and `SendToUser` secret requests | Skip with the line. Hermes (`agent/`) is this repo's long-running agent. |
| Bugbot | Bugbot comments on a GitHub PR are ordinary review threads, so triage them with the forge command that the step gives. Claude Code Review threads are triaged the same way. Skip a step that starts, waits for, or configures Bugbot when the PR has no Bugbot check or comment. |
| Cursor cloud agents | `environment: "cloud"` maps to a worktree, as in Subagent fields. Skip a step that needs the cloud agent itself, such as its dashboard status or its own machine. |
| A built-in PR tool | The **commit** skill, which opens the PR with `gh`. That is not a skip, so write no line. |
| Custom Modes | None. Start each new task with `/geovane:engage`. |
