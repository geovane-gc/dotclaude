---
name: create-formal-verification-skill
description: "Choose and run formal checks for consequential properties that tests rarely reach. Use for /create-formal-verification-skill, to model-check an interleaving, or to prove an invariant. Author a project-local skill only when explicitly requested and authorized."
disable-model-invocation: true
---

# Create a formal verification skill

Read [the Claude Code adapter](../../docs/harness/claude-code.md) once per session before you follow this skill. It maps the Cursor names this skill inherits from pstack to Claude Code.

A test checks particular cases. Formal verification checks every case in a stated scope, such as every order of steps in a model, every input up to a bound, or every input. This skill helps choose and verify a consequential property. Report the scope and result in conversation. Before writing a project-local skill, obtain the user's explicit request and authorization for the Markdown files involved.

## Choose the target from the code

Answer from the codebase, and ask the user only what you cannot observe. If the user named an area or a bug, start there.

A good target is a promise the code makes, where a break harms users and tests rarely reach the case that breaks it. Choose the strongest such target in the repo, not the one that is easiest to verify.

## Let the question choose the tool

Start with any verifier the project already uses. Pick the least costly tool that answers the question. A model checker can explore event interleavings in a small design model. A verifier that runs on the code can check input properties such as overflow or data-structure invariants. A property that must hold at every size can need a proof. Follow the [verification depth guidance](../create-verification-skill/SKILL.md#choose-the-verification-depth) to decide whether generative tests would add evidence on the actual code. When the right tool is unavailable, report the unproved property and what would be needed to check it. Obtain authorization before introducing new verification tooling.

## What makes it good

- **True to the code.** Every part of the model or proof points to code that a reviewer can open. What the verification treats as one indivisible step is one indivisible step in the code. Names come from this repo.
- **Able to fail.** A check that you have never seen fail proves nothing. Show each property failing on a broken variant of the code it guards, such as a removed check or a reordered step.
- **Findings stay findings.** When the current code breaks the property, report it with the counterexample in the code's terms. Do not weaken the property or the model until it passes, and do not change product code unless the user asks.
- **Honest about scope.** Say what is verified, under which bounds and assumptions, and what is left out. A pass covers the model or the bound, not the whole system.
- **Readable without the tool.** State the property and the harm in one plain sentence each. Tell a counterexample as a short sequence of steps in the code's words.
- **Cheap to rerun.** One command, a reproducible tool version, and a run short enough that the next agent will use it on every relevant change.
- **Kept in step with the code.** Record which files and functions each check covers, and the commit at which you last confirmed that the verification describes them. When the covered code changes after that commit, the next agent can see that the verification needs another look.

## Generate the verify skill

Run this section and the generated-skill check only when the user explicitly requested and authorized the files. Otherwise hand off the evidence from the check you actually ran.

Write a project-local skill with frontmatter that names the area and says when to use it. Without frontmatter, the skill never registers. From the skill alone, the next agent must be able to tell whether a change touches the verified code, run the check, tell a real bug from a modeling error, and update the verification when a change is intended. Put the coverage record and the sync commit in the skill, and tell the next agent to move the sync commit forward only after it confirms that the verification describes the code at the new commit. Use this repo's real commands, paths, and nouns, and leave no placeholders.

If the check is a TLA+ model, tell the next agent to read every result with the [`/statechart`](../statechart/SKILL.md) skill. It shows each invariant violation the checker finds as its shortest path in plain words. When the check passes, `/statechart` draws a chart of how the system moves between states. Refer to `/statechart` by name. Its commands, options, and file paths change between releases and machines, so copy none of them into the generated skill or its scripts.

## Prove it before you hand off

Follow the generated skill once, as the next agent would, on a scratch change that breaks the property in the real code. It must catch the break. Then drop the scratch change and confirm that the check is back where it started: passing, or failing only on the findings you will report. A verify skill that was never run is a draft. If the skill misses the break or a step does not run, fix the skill or the verification, not the scratch change.

## Hand off

Report results using [Prove It Works](../principle-prove-it-works/SKILL.md#report-observed-results). Include the tool, bounds, model assumptions, and coverage gaps. If you generated a skill, point to `/maintain-formal-verification-skill` for keeping it in sync.
