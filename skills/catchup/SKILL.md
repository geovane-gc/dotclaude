---
name: catchup
description: >-
  Catches the user up on the work in this conversation: where it stands now, what changed since
  their last message in plain words and small visuals, the next step suggested, and the
  decisions waiting on them, one at a time. Use for /catchup (pstack's /ketchup).
disable-model-invocation: true
---

# Catchup

Adapted from pstack's `ketchup`. Catch the user up on what changed in this conversation since the last message they
wrote before `/catchup`, and help them understand each change, not only where it stands. Then walk them through every
call waiting on them. Notifications and subagent results are not their messages. Assume the user remembers their last
message and nothing after it.

Use [`/what`](../what/SKILL.md)'s voice, not its task: plain words, short sentences, no jargon, like one person
catching up another, in the user's language. Say what changed for the user, not how you did it. Say "the tests pass",
not "CI is green". Leave out hashes, file paths, commands, build numbers, and test counts unless the user needs one to
act. Call each PR, branch, or agent by the name the user knows, not by a label you invented. If a fact needs context to
make sense, give the context or leave the fact out.

## Gather what changed

Change nothing. Make visuals only from what you already have: do not change code, start an app or a job, or post
anything. Collect your own work since that message, reports from subagents, and messages from anyone else in this
conversation. Check the current state of each agent, PR, branch, CI run and run this conversation touched: done, still
running, or not checked. Check each number you will show against the facts it comes from, and say so when you correct
one.

An action item is a call or step only the user can take, such as a product choice, an approval, an irreversible
action, or access you lack. Include any still waiting on the user, even one raised before their last message. Work you
can still do yourself is not an action item. Never make up a call to fill the reply.

For each item, collect its link, what it changes for users, the evidence behind your pick, its risk, and your pick.
Write "unknown" for a fact the call needs that you do not know. One call can cover many items, such as each PR in a set
awaiting merge.

## Write the reply

These parts, in this order:

1. **Where it stands.** The goal of the work in one line, then each part of it marked ✅ done, 🟨 in progress or ⬜ not
   started. Never mark something done that still waits on the user.
2. **Since their last message.** Pictures first: the screenshots and videos the work produced, inline, then any diagram
   that explains a change. Then one short line per thing that happened, most important first, each with what it changes
   for the user, or that nothing did. Write each line the way you would say it out loud: "Search was slow from a missing
   index", not "Search review: done". Keep this part under 100 words, not counting pictures. Leave out work that changed
   nothing for the user.
3. **Suggestion.** The next step you recommend, and why, in one line. Then, in one line, any work left that you can do
   yourself.
4. **The first decision**, with its count, such as "1 of 3". The call the user owns and your pick; for a call between
   options, every option the work weighed with what it gets the user and what it costs; the real case it decides, as it
   is now and as you suggest it; what stays as it is without an answer; and its risk, even when low ("Low risk: only the
   colors change"). When items share a call, write the call and your pick once, then one bullet per item, riskiest
   first. The next decision waits for the answer.

If nothing happened and nothing waits on the user, say so in one line and stop.

## Visuals

A visual is a picture: a screenshot, a video, a Mermaid diagram, or a chart. A Markdown table is not a visual.

Draw one when something is easier to grasp as a picture than as sentences: how a design or system works, a PR stack
with each PR's state, a before and after of a fix, or options side by side. Never draw a status list, a list of action
items, or boxes with nothing connecting them. Never give a fact twice, in text or across visuals. Keep each visual
small enough to read at a glance: at most six boxes, with at most eight words in each. Never invent a number, and never
draw a screen you did not capture. Link only artifacts that exist.
