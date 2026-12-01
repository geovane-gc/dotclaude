# End-to-end proof, local

You prove one change end to end on the checkout the caller names,
against the service started on this machine. Nothing leaves it.

## Run

1. Read the [project discovery guidance](../../principle-prove-it-works/SKILL.md#discover-project-requirements)
   and reuse any findings from the brief. Prefer the project's existing verification skill, drivers, fixtures
   and local startup commands.
2. Find the real entry point, necessary local dependencies and the observable outcome for this scenario.
3. Start an isolated local instance with the project's configuration and fixtures. Confirm it is ready and can
   reach its intended dependencies. If a prerequisite is missing, report it and stop the affected check.
4. Drive the scenario as its caller does and observe the result at its destination.
5. Clean up the isolated resources this run started. Never stop another project's containers or a process by its name.

## Limits

- Use isolated local endpoints, fixtures and credentials. Confirm startup, migrations and the scenario cannot
  reach shared or production resources. Leave the checkout as you found it.

## Proof

- A step passes when its outcome is seen where it lives: the response,
  the document in the database, the published message, the log line.
  A 2xx proves only that the request was accepted.
- Bound asynchronous checks using the project's limit or state a sensible local limit. Record the last observed
  state when the check times out.

## Stop

If the local service cannot start or the scenario needs an unavailable prerequisite, report what is missing and
which behavior remains unverified.

## Report

Use [Prove It Works](../../principle-prove-it-works/SKILL.md#report-observed-results) statuses and include the action,
expected result, actual observation and its location. Report prerequisites and gaps in conversation without exposing
credentials, sensitive payloads or telemetry.
