# linear-notion-sync — Manual

A Claude Code skill that mirrors **Linear issues into an existing Notion database**. Linear is the source of truth; Notion is a read-only mirror kept in sync by re-running the skill.

- **Direction:** one-way, Linear → Notion.
- **Team-agnostic:** nothing is hardcoded to a specific squad, database, person, or status naming. The target DB, Linear team, field mapping and status mapping are supplied per run (flags) or discovered from the live Notion schema.
- **Fields synced:** title, description, assignee, status, plus any constant properties you pass via `--set`.
- **Idempotent:** issues already synced are updated in place (matched by a sync-key property) — re-running never creates duplicates.

---

## 1. Requirements

Two MCP servers must be connected in Claude Code:

- **Linear** — read access to the team/project you want to sync.
- **Notion** — write access to the target database.

Check with `/mcp`. If either is missing, connect it before running the skill.

This skill can be installed as a personal skill under `~/.claude/skills/` or shipped inside a plugin. Once installed, invoke it as a slash command in any project.

---

## 2. One-time Notion setup

The database you sync into must have:

| Role | Notion property | Type | Notes |
|---|---|---|---|
| Title | any | Title | required |
| Description | any (or page body) | Text | optional; falls back to page body |
| Assignee | any | Person | optional; falls back to text/select |
| Status | any | Status / Select | required |
| **Sync key** | e.g. `Linear ID` | Text or URL | **required** — the matching key that makes re-runs idempotent |

The skill **auto-discovers** these by intent, so the property names don't have to match anything specific — `Name`/`Task`/`Título` all work for the title, etc. The one hard requirement is the **sync-key property**: add a Text (or URL) property (suggested name `Linear ID`) before the first run. Without it the skill stops, because it can't dedupe and would create duplicates.

> **View filters matter.** If a view in your DB filters on a property Linear doesn't provide (e.g. a squad tag), pass `--set <prop>=<value>` so every synced page gets it — otherwise those pages are invisible in that view. The skill warns you when it detects this.

---

## 3. Usage

Run it as a slash command. The target DB and team are **not** stored anywhere, so the minimal run passes both:

```
/linear-notion-sync --db <notion-url-or-id> --team <linear-team>
```

### Flags

| Flag | Meaning |
|---|---|
| `--db <url-or-id>` | **Required.** Target Notion database (URL or id). No default. |
| `--team <name-or-key>` | **Required.** Linear team to pull from. If omitted, the skill lists teams and asks. |
| `--assignee me\|all\|<name>` | Whose issues to sync. **Defaults to `me`** — each user syncs their own issues. `all` syncs everyone on the team. |
| `--project <name>` | Restrict to one Linear project. |
| `--cycle current` | Restrict to the team's active cycle. |
| `--state all\|active` | `active` (default) skips Done/Canceled; `all` syncs everything. |
| `--limit N` | Cap the number of issues synced this run. |
| `--dry-run` | Print the full plan (create/update/adopt/flag per issue) without writing anything. |
| `--sync-key <prop>` | Name of the sync-key property, if auto-detection can't find it. |
| `--map <field>=<prop>` | Override a field mapping. `field` ∈ `title\|description\|assignee\|status`. Repeatable. |
| `--status <LinearState>=<NotionOption>` | Force a status mapping. Repeatable; wins over auto-mapping. |
| `--set <prop>=<value>` | Force a constant property on every synced page (e.g. a squad tag a view filters on). Repeatable. |

### Examples

```
# Preview — writes nothing
/linear-notion-sync --db https://notion.so/... --team Payments --dry-run

# Sync active issues assigned to you
/linear-notion-sync --db https://notion.so/... --team Payments

# Sync everyone on the team, all states
/linear-notion-sync --db https://notion.so/... --team Payments --assignee all --state all

# DB has non-obvious property names and a view that filters on a squad tag
/linear-notion-sync --db https://notion.so/... --team Payments \
  --map title=Task --map status="Stage" --set Squad=Payments

# Force a couple of status mappings the auto-mapper got wrong
/linear-notion-sync --db https://notion.so/... --team Payments \
  --status "In Review"=Reviewing --status Triage=Backlog
```

---

## 4. How status mapping works

The skill reads Linear's workflow states (with their type: backlog / unstarted / started / completed / canceled) and your Notion Status/Select options, then resolves each state in this order:

1. **`--status` override**, if you passed one for that state.
2. **Exact name match** (Linear `In Progress` → Notion `In Progress`).
3. **By type**, picking the first Notion option that exists:

| Linear type | Preferred Notion option (first that exists) |
|---|---|
| `backlog` | Backlog → Not started → To Do |
| `unstarted` | To Do → Not started → Backlog |
| `started` | In Progress → Doing → In Review |
| `completed` | Done → Complete → Closed |
| `canceled` | Canceled → Cancelled → Done |

The resolved map is printed each run. If a state can't be mapped and has no `--status` override, the skill asks before writing.

---

## 5. What each run does

1. Resolves the target DB (`--db`) and reads its schema — identifying Title/Status/Assignee/Description/sync-key properties by intent, plus which properties its views filter on.
2. Pulls matching Linear issues (paging through all results).
3. Builds the status map and matches existing Notion pages by sync key (then exact title, then task-identity for pre-existing manual pages).
4. Produces a plan: **CREATE / UPDATE / ADOPT / FLAG / SKIP** per issue.
5. Writes to Notion (unless `--dry-run`; confirms first for large batches).
6. Prints a summary and anything needing manual attention.

---

## 6. Guardrails

- **One-way only** — never writes back to Linear.
- **Nothing hardcoded** — no default DB, team, person, or status naming; all from flags or runtime discovery.
- **No deletes** — pages for issues removed from Linear are reported as orphans, never deleted.
- **Idempotent** — safe to re-run; matches on the sync key first, and refuses to run without a sync-key property.
- **Respects view filters** — warns when a view filters on a property no synced page will have.
- **Asks when unsure** — ambiguous property/status mapping or unmatched assignees are surfaced, not guessed.

---

## 7. Troubleshooting

| Symptom | Cause / fix |
|---|---|
| "No sync-key property found" / skill stops | Add a Text or URL property (e.g. `Linear ID`) to the DB, or pass `--sync-key <prop>`. |
| Duplicate pages appear | Sync-key property was missing or unpopulated on earlier runs. Add/point to it and re-run to backfill. |
| Pages missing from a Kanban/filtered view | A view filters on a property the pages lack. Pass `--set <prop>=<value>` for it. |
| Assignee left blank | No Notion user matched the Linear assignee's email/name. Invite them to Notion or map a text assignee property with `--map assignee=<prop>`. |
| Status not set | Linear state had no mappable Notion option — check the printed map and add `--status` or a matching option. |
| "Server not connected" | Connect Linear/Notion via `/mcp`. |
| Nothing synced | Check `--team`/`--project`/`--state` and `--assignee` filters (default `active` skips Done/Canceled; default `me` only your issues). |

---

## 8. Customizing

Behavior is driven entirely by flags and runtime discovery — there is no config file to edit. To change defaults (e.g. always sync a squad tag, or a fixed status mapping), bake the flags into whatever invokes the skill (a slash-command alias, a scheduled routine's prompt, or a team runbook). The skill file itself stays generic so every squad shares one copy.
