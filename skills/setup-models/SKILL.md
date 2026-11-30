---
name: setup-models
description: Configure which model and effort each role of the geovane harness uses (code, judgment and prose, review panels, routine workers) and at what reasoning budget. Writes ~/.claude/rules/geovane-models.md, which overrides the skill defaults. Use for /setup-models, "configure models", "model budget", or changing the harness's model choices.
disable-model-invocation: true
---

# Setup models

Adapted from pstack's `setup-pstack` for Claude Code. Write `~/.claude/rules/geovane-models.md`, a rule Claude Code
loads into every new session, that sets the model per role.

## Steps

### 1. Detect available models

The models are the `model` values the `Agent` tool schema lists, each with an effort from its `effort` values. A
`geovane:delegate` spawn takes only `sonnet` or `opus` at `medium` or `high` (the `agent-model-cap` hook refuses the
rest), so those four pairs are the choices for every role. The plugin's other agents (`geovane:engineer`,
`geovane:judge` and the rest) run on the model in their own file and no rule changes them.

### 2. Load current state

If `~/.claude/rules/geovane-models.md` exists, read it and treat its `# budget` line and its role values as the
current choices. Otherwise start from the defaults in step 5. Drop a line whose role is not in step 5 and tell the
user which.

### 3. Budget, map, and confirm

**(a) Ask for a budget** with `AskUserQuestion` (plain text in `-p` mode). Offer these options with these exact
labels, and name the current budget when the rule records one. With no rule, say that `large` matches the defaults.

- `large — high reasoning`
- `small — medium reasoning`

**(b) Apply it.** `large` keeps every default. `small` sets every role's effort to `medium` and keeps its model. On a
re-run, keep any role the user set by hand.

**(c) Show the roles and confirm.** Show every role with its value and ask whether to accept as-is or change specific
roles. For panel roles (`arena runners`, `interrogate reviewers`) the value is a list, and one subagent runs per entry,
so the list length sets the count. `arena cross-judge pool` is also a list: Arena runs one judge, the first entry of a
family other than the parent's. `swarm workers` is the default for routine work and for every swarm worker unless a
race assigns another model per arm.

### 4. Validate

Every value is `sonnet` or `opus` followed by `medium` or `high`. If a choice is outside that, ask again.

### 5. Write the rule

Write `~/.claude/rules/geovane-models.md` with no frontmatter: the comment lines, a `# budget` line with the chosen
label, and one line per role, using the labels engage uses. Overwrite the whole file so re-runs stay idempotent.
Never put the role lines in `CLAUDE.md` or `AGENTS.md`. Shape:

```
# geovane model configuration. One line per role. Delete a line to fall back to the skill default.
# Values are `<model> <effort>`: model sonnet or opus, effort medium or high.
# budget: large (high)
feature, refactoring: opus high
bug-fix: opus high
perf-issue: opus high
hillclimb: opus high
judgment and prose: opus high
arena runners: opus high, sonnet high
arena cross-judge pool: sonnet high, opus high
swarm workers: sonnet medium
interrogate reviewers: opus high, sonnet high
```

The code roles apply to a `geovane:delegate` that writes code. In the Bug fix, Feature and Refactoring playbooks the
code goes to `geovane:engineer`, which keeps the model of its own file.

### 6. Confirm

Tell the user the rule was written and that it applies to new sessions. Re-running this skill updates it.

### 7. Offer a verification skill (optional)

Check whether the project has a way to drive the real app for proof (a `verify-*` skill, or an existing harness). If
not, offer once: "want a project-local verification skill, so agents can drive the app the way a user does and prove
changes work? I can generate one with /geovane:create-verification-skill." On yes, run the
[create-verification-skill](../create-verification-skill/SKILL.md) skill. On no, move on without pushing.

### 8. Offer a formal verification skill (optional)

Check whether the project already has a formal verification skill (a project skill that runs a model checker, a proof,
or another verifier against the code). If not, offer once: "want a formal verification skill, so agents can prove a
key property of your code holds in every case in scope, not only the cases tests reach? I can generate one with
/geovane:create-formal-verification-skill." On yes, run the
[create-formal-verification-skill](../create-formal-verification-skill/SKILL.md) skill. On no, move on without
pushing.
