### Feature

**You own the design. Plan, review, verify.** Delegate implementation. Stay in the lead.

1. Trace the affected subsystem with the **how** skill.
2. Decide whether to run the **architect** skill per `../references/architect-decision.md`. When the shape crosses a function boundary, the answer is yes.
3. Write the throughput checkpoint as four todo items. A dimension that genuinely does not apply (single file, no fan-out) keeps its item with `n/a: <reason>` rather than being dropped:
   - **Blocking first steps.** Gates run before fan-out.
   - **Independent workstreams.** Disjoint files, services, or layers parallelize. Shared writes serialize.
   - **Shared mutable state.** Default to splitting the target (the **separate-before-serializing-shared-state** principle skill). Serialize only for real invariants.
   - **Smallest safe decomposition.** If one worker is best, name why.
4. Spawn a `geovane:engineer` per workstream with `task.md` and `sketch.md` to read, and the paths of `explanation.md` and `rationale.md` to open only for a question the sketch leaves. Without a sketch, it reads `task.md`, `explanation.md` and the trail's `decision` notes. The brief names the file paths, the data shape and its organizing structure per **principle-model-the-domain** (a state machine over scattered booleans, a table or registry over branching, a typed model over repeated shape assumptions), chosen before the engineer writes logic, and the success criteria, per **principle-what-not-how**. When the implementation admits multiple valid shapes (error handling, abstraction layer, test structure), delegate via the **arena** skill instead, so the runners surface the alternatives and the cross-judge guards the pick. Port shared-primitive improvements to all consumers and verify each.
5. Verify the use case from its entry point with the project's checks and conventions. Apply Prove It Works to cover material failure modes and reuse the engineer's evidence where it answers the claim. Where an important contract, persisted outcome or integration remains unproven, run the project's verifier or [local end-to-end proof](../references/e2e-local.md) on the worktree. Identify any checks that require a later lifecycle stage.
6. Shape the delivery with the **sequence-verifiable-units** principle skill: one pull request per thing the **commit** skill can ship alone, follow-ups stacked.
7. If the design is contested, run **interrogate** before shipping.
8. When the trail has a `docs` line, write it with the **spec** skill.
9. Run **Opening a PR**.
10. Run the **Babysit** playbook in `drive` mode until the pull request is approved.

Code-coupled work (one feature, one migration) goes to a single owner with the checkpoint inline. Parent-level fan-out is for slices that produce independent artifacts (audits, cross-subsystem investigations, competing experiments). Rewrite the checkpoint at phase boundaries. Spawn a fresh owner rather than chaining interrupts.

**Reply:** each pull request link, what changed and for whom, what you chose and why, the throughput checkpoint, how it was proved and what stays unproven, the decisions left open. Tables for design alternatives.
