---
name: linear-notion-sync
description: One-way sync of Linear issues into an existing Notion database — mirrors title, description, assignee, status, and (optionally) team. Updates already-synced pages in place (no duplicates). Use when the user runs /linear-notion-sync or asks to sync/mirror Linear tasks to Notion.
user-invocable: true
argument-hint: "--db <url-or-id> --team <name-or-key> [--assignee me|all|<name>] [--project <name>] [--cycle current] [--state all|active] [--limit N] [--dry-run] [--sync-key <prop>] [--map linearField=notionProp] [--status LinearState=NotionOption] [--set prop=value]"
allowed-tools: mcp__claude_ai_Linear__list_issues, mcp__claude_ai_Linear__get_issue, mcp__claude_ai_Linear__list_issue_statuses, mcp__claude_ai_Linear__list_teams, mcp__claude_ai_Linear__list_users, mcp__claude_ai_Linear__get_user, mcp__claude_ai_Notion__notion-fetch, mcp__claude_ai_Notion__notion-query-data-sources, mcp__claude_ai_Notion__notion-create-pages, mcp__claude_ai_Notion__notion-update-page, mcp__claude_ai_Notion__notion-search, mcp__claude_ai_Notion__notion-get-users
---

## Purpose

Mirror Linear issues into an **existing** Notion database. Linear is the source of truth; Notion is the mirror. The sync is **one-way (Linear → Notion)** and **idempotent**: issues already synced are updated in place, matched by their Linear identifier — running the skill twice never creates duplicates.

This skill is **team-agnostic**. Nothing about a specific squad, database, person, or status naming is hardcoded: the target database, the Linear team, the field mapping, and the status mapping are all supplied per run (via flags) or discovered at runtime from the live Notion schema. It is safe for any team to run from a shared config.

## Configuration model

There is **no fixed target and no stored config**. Every run is driven by:

1. **Flags** — `--db` and `--team` identify the target DB and source team (required; the skill asks if missing). Optional flags override discovery.
2. **Auto-discovery** — the skill reads the live Notion database schema (properties, types, options) and the team's Linear workflow states, then maps them by intent. Overrides via `--map`, `--status`, `--sync-key`, and `--set` win over discovery.

Because config is passed per run, the same skill serves every squad, and a scheduled/non-interactive run just needs the flags baked into its prompt.

## Arguments

Arguments: $ARGUMENTS

**Required (ask if missing — never assume a default DB or team):**
- `--db <url-or-id>`: target Notion database (URL or page/DB id).
- `--team <name-or-key>`: Linear team to pull from (name or key). If omitted, call `list_teams` and ask.

**Filters (optional):**
- `--assignee me|all|<name-or-email>`: whose issues to sync. **Defaults to `me`** — resolves to whoever runs the skill, so each user syncs their own issues by default. `all` syncs every assignee on the team; a name/email restricts to that person.
- `--project <name>`: restrict to a Linear project.
- `--cycle current`: restrict to the team's active cycle.
- `--state all|active`: `active` (default) skips Done/Canceled issues; `all` syncs everything.
- `--limit N`: cap number of issues synced this run (default: no cap, but page through all results).
- `--dry-run`: compute and print the full plan (create/update/skip/flag per issue) without writing to Notion.

**Mapping overrides (optional — discovery is the default):**
- `--sync-key <property>`: the Notion property used as the idempotency key (a `rich_text` or `url` property holding the Linear identifier/URL). If omitted, auto-detect a text/url property named like "Linear ID" / "Linear URL". See Step 4.
- `--map <linearField>=<notionProperty>`: override a field mapping. `linearField` ∈ `title | description | assignee | status`. Repeatable.
- `--status <LinearStateName>=<NotionOption>`: force a specific status mapping. Repeatable; wins over discovered/type-based mapping.
- `--set <property>=<value>`: force a constant Notion property value on **every** page written this run. Repeatable. Use this for a property that a DB view filters on but Linear doesn't provide (e.g. a squad tag: `--set Team=Payments`). This replaces the old hardcoded "always set Team" behavior — see Step 1.4.

## Prerequisites

Both MCP servers must be connected: **Linear** (`mcp__claude_ai_Linear__*`) and **Notion** (`mcp__claude_ai_Notion__*`). In this harness these tools are deferred — before calling any of them, load their schemas once via:
`ToolSearch("select:mcp__claude_ai_Linear__list_issues,mcp__claude_ai_Notion__notion-fetch")` and expand further as needed. If either server is not connected, stop and tell the user to connect it.

## Instructions

### Step 1 — Resolve and inspect the Notion database
1. Resolve the target DB from `--db`. If `--db` is missing, **stop and ask** — there is no default database.
2. Fetch the database with `notion-fetch` (or `notion-query-data-sources`) to read its schema. Record its **property names and types**, and identify these target roles by intent (do not assume names; confirm with the user if ambiguous):
   - **Title** property (type `title`) — required.
   - **Description** target — a `rich_text` property if one exists, otherwise the **page body**.
   - **Assignee** — a `people` property (preferred) or a `rich_text`/`select` fallback.
   - **Status** — a `status` or `select` property.
   - **Sync key** — a `rich_text` or `url` property holding the Linear identifier/URL. See Step 4.
   - Any additional properties targeted by `--map` or `--set`.
3. Apply `--map` overrides on top of the discovered roles. If a required role (Title, Status) cannot be resolved from discovery or `--map`, list the DB's actual properties and ask the user to map them before proceeding.
4. Read the DB's **views and their filters** (they come back in the same `notion-fetch` result). Any property a view filters on is effectively **required on every synced page** — a page missing it silently disappears from that view and reads to the user as "never synced". For each such property:
   - If Linear provides the value (e.g. status, assignee), always set it.
   - If Linear does not (e.g. a squad/team tag the DB filters on), it must come from `--set`. If a view filters on a property that is neither Linear-derived nor covered by `--set`, **warn the user** that synced pages will be invisible in that view until they add a `--set` for it.

### Step 2 — Resolve the Linear source
1. Resolve `--team`. If omitted, call `list_teams` and ask which team.
2. Build the Linear query from flags (team, project, cycle, state). **By default pass `assignee: "me"`** so only the current user's issues sync; pass no assignee filter when `--assignee all`, or resolve a specific name/email otherwise. Use `list_issues` and **page through all results** (follow pagination cursors) unless `--limit` caps it.
3. For each issue capture: identifier (e.g. `ENG-123`), title, description (markdown), assignee (name + email), and Linear workflow state (name + type).

### Step 3 — Build the status map
1. Call `list_issue_statuses` for the team to get Linear's states and their **type** (`backlog`, `unstarted`, `started`, `completed`, `canceled`).
2. Read the Notion Status/Select options from the DB schema (Step 1).
3. Resolve each Linear state to a Notion option in this precedence:
   1. **`--status` override** for that state, if given.
   2. **Exact name match** (Linear `In Progress` → Notion `In Progress`).
   3. **By Linear state type**, picking the first Notion option that exists from these ordered candidates:

      | Linear type | Preferred Notion option (first that exists) |
      |-------------|---------------------------------------------|
      | `backlog`   | Backlog → Not started → To Do |
      | `unstarted` | To Do → Not started → Backlog |
      | `started`   | In Progress → Doing → In Review |
      | `completed` | Done → Complete → Closed |
      | `canceled`  | Canceled → Cancelled → Done |

4. Print the resolved status map and any unmapped states. If a Linear state has no reasonable Notion target and no `--status` override, ask the user before writing.

### Step 4 — Identify the sync key (idempotency)
The sync key is the Notion property that stores each page's Linear identifier so re-runs update instead of duplicate.
1. Use `--sync-key` if given; else auto-detect a `rich_text` or `url` property whose name matches "Linear ID" / "Linear URL" / "Linear" (case-insensitive).
2. **If no sync-key property exists, STOP** and tell the user to add a text (or URL) property to the database (suggested name: `Linear ID`) — without it the sync cannot be idempotent and would create duplicates. Do not proceed.

### Step 5 — Match each Linear issue to an existing Notion page (dedup)
A Notion DB often already contains manually-created pages that are the **same task** as a Linear issue but worded differently — a translation, or a shortened/reworded title. **These must NOT be recreated.** Match in this priority order:

1. **By sync key** (primary). Exact match on the Linear identifier → this is the synced page.
2. **By exact title** (`Title` == Linear title) among pages with an empty sync key.
3. **By task identity (semantic)** — the same underlying task despite different wording or a different language. To do this safely:
   - Narrow candidates to the smallest high-signal set — e.g. when `--assignee me`, pages assigned to that same person and with an empty sync key.
   - Compare Linear title/description against candidate titles, accounting for translation and rewording. Fetch a candidate's page content only when the title alone is ambiguous.
   - **HIGH confidence** it's the same task → **adopt** it (Step 6). **Ambiguous / medium confidence → DO NOT merge and DO NOT create; FLAG it** for the user to decide manually. Never collapse two genuinely-different tasks.
4. **No match** → genuinely new task → CREATE.

### Step 6 — Plan the action per issue
- **Adopt (matched existing page):** set its sync key, set every `--set` property, and **always update its Status** to the mapped Linear status (this is the primary reason to sync). **Preserve the existing Title and Description** unless the user asks otherwise — pre-existing pages are often curated (e.g. translated titles). Ensure the Assignee is correct.
- **Create (new task):** all mapped fields — Title, Description (+ page body), Assignee, Status, sync key — plus every `--set` property.
- **Update (already-synced, matched by sync key):** patch only changed fields; **always keep Status in sync with Linear**, and set any `--set` property that is empty or wrong (pages from older runs may lack them).
- **Flag (ambiguous):** write nothing; list it as "possible duplicate of <page>".
- Never delete/archive pages (the Notion connector has no delete tool anyway — surface orphans/dupes for manual cleanup).

Assignee mapping: resolve the Linear assignee to a Notion person via `notion-get-users` (match on email, then name) at runtime — do not rely on any hardcoded user list. If no Notion user matches, leave assignee empty and note it. Never guess a different person.

Print a concise plan table: `identifier | action | title | status → notionStatus | assignee | <set props>`.

### Step 7 — Execute (skip entirely if --dry-run)
1. If not `--dry-run` and more than ~10 writes are planned, show the plan and get user confirmation first.
2. **CREATE**: `notion-create-pages` in the target DB — set Title, Status, Assignee, sync key, and every `--set` property; put the description markdown in the page body (and/or the description rich_text property).
3. **UPDATE / ADOPT**: `notion-update-page` — patch only what changed; refresh the description body if it differs and it is a create/own page.
4. Always write the sync key on every page so the next run matches; always set every `--set` property.
5. Handle failures per-issue: log and continue; never abort the whole run on one bad page.

### Step 8 — Report
Summarize: created N, updated M, adopted A, flagged K, skipped S, failed F. List anything needing manual attention (unmapped status, unmatched assignee, missing sync-key property, view-filter property not covered by `--set`). If `--dry-run`, state that nothing was written.

Before reporting a page as "in sync", confirm it satisfies the DB's filtered views (Step 1.4) — a page missing a filtered property is not discoverable by the user even though its other fields look correct. Report such pages as needing a fix, not as in sync.

## Guardrails
- **One-way only.** Never write back to Linear.
- **Idempotent.** Always match on the sync key before creating; never proceed without a sync-key property.
- **Nothing hardcoded.** No default DB, team, person, status naming, or Notion user IDs — everything comes from flags or runtime discovery.
- **Respect view filters.** Every property a DB view filters on must be set on every synced page (from Linear, or via `--set`), or the user must be warned the page will be invisible.
- **No destructive deletes.** This skill never archives or deletes Notion pages, even if a Linear issue disappears (mention orphans in the report instead).
- **Ask when ambiguous** about property or status mapping rather than guessing schema.
