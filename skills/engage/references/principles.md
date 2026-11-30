# Principles

Each line names a principle, when it applies and what it says. The full text is in
`../../principle-<name>/SKILL.md`.

- **attack-the-premise**: Apply when two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before you write another fix that assumes it.
- **boundary-discipline**: Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions.
- **build-the-lever**: Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. Build the tool that does it or proves it (codemod, script, generator, or a skill your subagents follow) instead of working by hand. The tool is the artifact a reviewer can rerun.
- **concept-not-case**: Apply when writing text an agent will read: a skill, an agent, a rule, a CLAUDE.md or a knowledge base file. State the general idea, not the case that taught it.
- **cost-aware**: Apply before every tool call and every request to an agent. Everything costs tokens: each turn re-sends the whole context and each request is worked out in full, so do the job in few turns and ask for what the next decision needs.
- **encode-lessons-in-structure**: Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text.
- **exhaust-the-design-space**: Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. Build 2-3 competing prototypes and compare side by side before committing.
- **experience-first**: Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished features over more rough ones.
- **explain-the-number**: Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a latency, or an eval result. Find what limits it, and rule out that it measured something other than the work you think.
- **fix-root-causes**: Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate.
- **follow-the-existing-pattern**: Apply before naming, placing or shaping anything new in code. Find the nearest existing analogue and copy its pattern instead of inventing a variant.
- **foundational-thinking**: Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. Get the data structures right so downstream code becomes obvious.
- **guard-the-context-window**: Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads.
- **keep-to-the-card**: Apply when the change grows past what the card asked: an extra hardening, a new binding, a side behavior change, a review finding that widens the scope, or a restore that turns into a redesign. The pull request does what the card asks; everything else becomes a proposed follow-up.
- **laziness-protocol**: Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem.
- **make-operations-idempotent**: Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Converge to the same end state regardless of partial prior runs.
- **migrate-callers-then-delete-legacy-apis**: Apply when introducing a new internal API while old callers still exist. Migrate callers and delete the old API in the same wave instead of preserving compatibility layers.
- **minimize-reader-load**: Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader's head; collapse one-caller wrappers and shrink mutable scope.
- **model-the-domain**: Apply when writing stateful logic, or when code branches a lot or repeats a shape assumption across files.
- **never-block-on-the-human**: Apply when tempted to ask 'should I do X?' on reversible work.
- **one-name-per-concept**: Apply when naming a field, parameter, event attribute, column or log key that carries something the system already names somewhere else. One concept keeps one name and one shape on every surface.
- **outcome-oriented-execution**: Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smooth intermediate states with throwaway compatibility code.
- **prove-it-works**: Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.'
- **record-before-side-effect**: Apply when code calls something outside the service that cannot be taken back: a payment, a signature, an order placed with a provider, a payout, a message sent. Write the record a retry will find before the call, derive the idempotency key from the entity, move status by compare-and-set, bound every retry, and treat an unconfirmed outcome as unknown.
- **redesign-from-first-principles**: Apply when integrating a new requirement into an existing design.
- **separate-before-serializing-shared-state**: Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize structurally only when one shared writer is a real invariant.
- **sequence-verifiable-units**: Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small units that each end in a verifiable state, check each before the next, and order delivery so the sequence proves itself to a reviewer.
- **size-by-consequence**: Apply when deciding how much mechanism a risk deserves: a guard, a helper, a retry, a lock, a validation, a test. Size it by what happens when it fails, and by what the rest of the code already accepts, not by whether the risk can be imagined.
- **subtract-before-you-add**: Apply when sequencing an addition, refactor, or rewrite. Remove dead code, redundant validators, and stub references first, then build on the simpler base.
- **test-behavior-not-implementation**: Apply when you write, change, or keep a test. Assert what the code's users can observe, so that the test fails when that behavior breaks and keeps passing when only the internals change.
- **type-system-discipline**: Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. Make illegal states unrepresentable, brand semantic primitives, parse external data at boundaries, exhaust variants, derive from authoritative schemas.
- **what-not-how**: Apply when handing work to an agent that holds the knowledge of how it is done, such as an engineer that reads the repo's rules: a brief, a fix request, a doubt about its diff. Say what is wanted, why and what proves it; the agent decides how.
