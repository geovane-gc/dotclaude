---
name: principle-test-behavior-not-implementation
description: "Apply when you write, change, or keep a test. Assert what the code's users can observe, so that the test fails when that behavior breaks and keeps passing when only the internals change."
disable-model-invocation: true
---

# Test Behavior, Not Implementation

A test is a claim about what users of the code can observe through its interface: return values, errors, state they can read back, and effects on outside systems. Private helpers, internal call order, and intermediate data are implementation.

Judge each test against two imagined edits:

- **Break the behavior** (a wrong value, a skipped or doubled effect). If the test still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself.
- **Change the internals** and keep every observable result. If the test fails, it is pinned to the implementation.

Keep a test that catches the first edit and survives the second. Rewrite or delete the rest. Drive the code through its public interface with a concrete input, and derive the expected value from the requirement. What an external service receives is behavior. A call to an internal helper is not. Pair "this never happens" with a case where it does happen. Assert the error type that callers branch on, not the message.

## In this harness

Shapes that fail the first edit, in the Kotlin and kotest code this harness usually meets: `shouldNotBeNull()`,
`shouldNotThrowAny`, `size shouldBeGreaterThan 0`, an HTTP status alone when another path of the same call answers that
status too, `verify { mock.call() }` with no payload, `coVerify(exactly = 0)` or `shouldBeEmpty()` alone, `f(a) shouldBe
f(a)`, and a restated constant, config default, table row or message string. Assert the status together with the body
field that tells this case from its neighbors (such as the error `code`), the stored document, the published event's
payload, or the payload a mock received. Keep relation checks across rows (a key in two tables, a parent that exists).
