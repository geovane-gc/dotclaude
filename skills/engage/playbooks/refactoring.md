### Refactoring

**You own the contract. The structure changes. The behavior does not.** Distinct from Feature, which adds behavior, and Bug fix, which corrects it.

If the cleanup reveals a missing feature or a real bug, split it out and ship it after the structural change, never inside it: it would break the pin. A redesign that changes behavior is a Feature. Large or cross-cutting structural work belongs to the **figure-it-out** skill. This playbook is the focused-to-medium change.

1. Learn the contract of the part involved with the **how** skill.
2. Name the structure the code is missing per **principle-model-the-domain**. Boring code stays when the shape is already clear and local. The reshape must delete branches or invalid states, not add indirection.
3. Name the target shape. State what the module layout, types, and call graph should be if built today (**principle-foundational-thinking**, **principle-redesign-from-first-principles**). Decide whether to run the **architect** skill per `../references/architect-decision.md`; if the target crosses a function boundary, the answer is yes.
4. Spawn a `geovane:engineer` with `task.md` and `sketch.md` to read, and the paths of `explanation.md` and `rationale.md` to open only for a question the sketch leaves. Without a sketch, it reads `task.md`, `explanation.md` and the trail's `decision` notes. Brief it to:
   - pin today's behavior first with a characterization test, snapshot, or equivalence harness that passes before any move. Type check and lint are not a pin;
   - subtract before it adds: delete dead code, collapse one-caller wrappers, drop redundant validators and orphan references (**principle-subtract-before-you-add**);
   - move in small behavior-preserving steps, each keeping the pin green, and move every caller of a changed interface in the same change, with no shim and no parallel old-and-new path (**principle-migrate-callers-then-delete-legacy-apis**);
   - check each rename in strings, docs, config and back-references.
5. Use the characterization check and project gates to verify behavior on the new revision. Apply Prove It Works to any remaining material risk. Use the project's verifier or [local end-to-end proof](../references/e2e-local.md) if the pin misses a consequential caller path. For a larger reshape, compare old and new outputs or replay a recorded baseline when the pin alone cannot establish equivalence.
6. Keep it only when the code got easier to read (**principle-minimize-reader-load**). If the diff does not lower reader load somewhere, revert it and stop.
7. Shape the commits with the **sequence-verifiable-units** principle skill: a subtraction, then the reshape, then any follow-on cleanup, each slice green before the next.
8. When the trail has a `docs` line, write it with the **spec** skill.
9. Run **Opening a PR**.
10. Run the **Babysit** playbook in `drive` mode until the pull request is approved.

**Reply:** the structure that changed, the pin it held against, the equivalence proof, the reader-load delta, what shipped and what got reverted. No new behavior.
