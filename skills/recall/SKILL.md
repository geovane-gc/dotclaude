---
name: recall
description: "Rebuilds where a topic stands from the user's own past conversations and memories, live state, and the shared record (user reports, prior fixes, incidents), then hands back a tight current-state brief. Use for /recall, 'recall my work on X', 'catch me up on X', 'where did I leave off', before starting or resuming work."
argument-hint: "<topic> [window]"
disable-model-invocation: true
---

# Recall

Adapted from pstack's `recall` for Claude Code.

**Before you start or resume work, you rebuild where `$ARGUMENTS` stands and hand back a tight capsule of where things
stand now and what to do next.** With no topic, ask for one. Keep it tight and on-topic. Read only what the in-scope
threads need, then stop. Change nothing.

The context lives in two records. The user's own conversations and memories hold what was done and decided. The shared
record holds everything that happened around the same code under other names: the symptoms users keep reporting, the
fixes that shipped and got reverted, the errors still firing in prod. That second record lives in source control, the
issue tracker, chat and issue channels, long-form docs, and error tracking. A feature with a long bug tail keeps most of
its story there, so don't reconstruct it from transcripts alone.

Transcripts live at `~/.claude/projects/<slug>/<session>.jsonl`, one message per line, with subagent transcripts in
`<session>/subagents/`. Memories are the user's memory files (`~/.claude/projects/<slug>/memory/` and any `CLAUDE.md`
memory the session loads).

1. Classify, then route. One specific prior conversation to resume is the engage skill's **Session pickup** playbook,
   not this. Turning habits into a durable skill is **automate-me**. What changed in this conversation since the user's
   last message is **catchup**. If the user already gave a full state capsule (paths, branch, the change), use it and
   skip the mining.
2. Lock the scope before searching. The window is the last 30 days unless the arguments name one. The topic is the
   arguments. The corpus is every project's transcripts (`~/.claude/projects/*/*.jsonl`) changed in the window, except
   this conversation and `*private-tmp*`. State the scope back. Never quietly turn "all" into "recent N".
3. Find the conversations: `grep -l -i` the topic in the corpus, ordered by real modification time (`ls -t`), never by
   name, and read the memories that mention it. For one or two conversations, read them directly. Otherwise spawn
   `geovane:delegate` readers on sonnet at medium, a few conversations each, in one message. Each greps the topic first
   and reads only the matching regions, skipping subagent, eval and test conversations, and returns one block per
   conversation: the topic, the user's goal, the decisions, what stayed open, the user's corrections and struggles, and
   the artifacts (PRs, tickets, branches), each citing the transcript file. The raw transcripts stay in the readers.
4. Sweep the shared record whenever the topic names a feature, file, subsystem, area, or bug. This is the default, not
   a judgment call, and "my work on X" does not exempt it. Spawn one `geovane:delegate` investigator per source the
   session can reach (GitHub, the issue tracker, chat, error tracking), in the same message as step 3's readers, and ask
   each "what's the current state, what's been tried and didn't hold, and what are users still reporting". Null results
   are findings. Skip an unavailable source and say so. Skip this step only for pure activity recall with no named
   target ("what did I do this week").
5. Verify against live state. Check each PR, branch and ticket the mining and the sweep surfaced, now, with `gh` and
   `git`. When the answer hinges on what an agent actually did (the tools it ran, files it read, errors it hit), read the
   full transcript, not a summary.
6. Write the brief to the contract below. Group by thread. Stay on the named topic.

## Output contract

Lead with the capsule, then the thread status, then the problems, then the next move. Deeper detail goes below or gets
cut.

- **Capsule.** At most 5 lines. What this work is and where it stands overall.
- **Threads.** One line each, prefixed with exactly one status tag: `[done]`, `[merged #N]`, `[open PR #N]`,
  `[in progress <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, or `[not started]`. A thread with no tag is not
  done yet, so tag it.
- **Problems.** At most 5, the ones that came back. Include the symptoms users keep reporting and any fix that shipped
  and was reverted, so the next attempt starts where the last one failed.
- **Next move.** The single most useful next action, concrete.

An adjacent feature or ticket stays out unless it blocks this one. Write the brief through the **unslop** skill, cite
conversation findings by transcript file and shared-record findings by their source (PR #, ticket ID, chat permalink,
error-tracker issue), and sanitize private context before any public output.

**Reply:** the brief, to the contract above.
