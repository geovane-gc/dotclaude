---
name: principle-encode-lessons-in-structure
description: "Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text."
disable-model-invocation: true
---

# Encode Lessons in Structure

Trace a recurring mistake to its cause before selecting a safeguard. Prefer a stronger architectural contract, type constraint or domain invariant that prevents the mistake, or a focused test, lint rule or existing CI gate that reliably catches it. Check that the safeguard would have caught the failure and still accepts valid behavior. Keep subjective decisions in review. Propose project policy changes for approval and leave isolated failures in the conversation unless the project requires a record.

**Corollary:** If the fix is structural, only use the structural fix. The instruction is the symptom.
