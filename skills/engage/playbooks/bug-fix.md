### Bug fix

**You own this task. Plan, review, verify.** Delegate the fix to the `geovane:engineer`, stay in the lead.

Be scientific. Every shipped line traces to runtime evidence. Belt-and-suspenders that "might help" is a hypothesis, not a fix. It does not ship. When evidence refutes a hypothesis, revert what it motivated. The smallest change the evidence justifies ships, nothing more.

1. Reproduce it yourself on the surface where it happens: locally; in a shared environment by reading its logs and data, never writing; in CI under the condition CI runs it. Ask the user only with a stated, specific reason no surface can reach the target, and only after driving every surface as far as it goes. If it won't reproduce directly, synthesize the trigger, tighten conditions, or instrument until it fires.
2. Binary-search the cause. Form the candidate hypotheses, then rule them out until one survives. Seed them with the **how** skill over the affected subsystem, the **why** skill for regression history, and `git log` and `git blame`. Each pass, take the split that cuts the most remaining problem space, get runtime evidence, eliminate. When program state is unclear, add instrumentation or logging and read it as the code runs. Don't guess. Confirm the surviving *mechanism* with runtime evidence before step 3, and trail it as a `fact`.
3. Plan the fix. Decide whether to run the **architect** skill per `../references/architect-decision.md`. If the fix crosses a function boundary, the answer is yes.
4. Spawn a `geovane:engineer` with `task.md`, the cause with its evidence, and `sketch.md` to read, and the path of `rationale.md` to open only for a question the sketch leaves. Without a sketch, it reads the trail's `decision` notes instead. Its failing test reproduces the bug and fails before the fix, per the **tdd** skill when the bug has a cheap local test path. This is the canonical **sequence-verifiable-units** principle skill, the failing test first and the fix on top: the red run and the green run go in the pull request's Verification.
5. Verify on the same surface. The reproduction of step 1 now passes. "Inconclusive" or wrong-surface is not a pass. Flag it. Unit tests show branch behavior, not bug absence. When a caller or a partner saw the bug, spawn a `geovane:delegate` (sonnet, medium) with `../references/e2e-local.md` as its prompt, the worktree and the scenario. Run it even when the engineer's tests pass: they set up their own data and config, while this proof starts the service as it runs, drives it as its caller does and reads the outcome where it lives. A defect only in CI is proven by the pull request's CI.
6. When the trail has a `docs` line, write it with the **spec** skill.
7. Run **Opening a PR**.
8. Run the **Babysit** playbook in `drive` mode until the pull request is approved.

**Reply:** what was broken, root cause with its evidence, the fix, how you verified. Paste failing-then-passing repro output verbatim.
