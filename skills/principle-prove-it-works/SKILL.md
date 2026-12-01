---
name: principle-prove-it-works
description: "Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.'"
disable-model-invocation: true
---

# Prove It Works

Verify the claim on the artifact and at the layer it describes. Run the feature, observe the resulting state, or inspect the diff, according to the claim. If a check fails, confirm that it exercised the right behavior on the right revision. Keep the check intact.

## Discover project requirements

Before choosing checks, inspect the target project's repo and directory instructions (such as `CLAUDE.md` or
`AGENTS.md`), architecture and security rules, test conventions and existing verification skills. Follow documented
commands to their manifests, scripts, CI workflows and required checks. Distinguish required gates from available
jobs. For operational changes, also find the project's readiness criteria, deploy and release procedures, and available
observability. If project requirements are missing or inaccessible, state the gap, use only reasonable local checks
supported by the checkout, and name your assumptions. Continue with the tooling the project has.

## Choose evidence by lifecycle stage

Apply [Size by Consequence](../principle-size-by-consequence/SKILL.md) to choose the least costly checks that cover the material failure modes and mandatory requirements. Reuse evidence for the same claim, revision and environment. Consider stages relevant to the request. A technique can serve more than one stage.

- **Pre-production.** Prove behavior, contracts and regressions with the project's local or CI checks. Use the [verification depth guidance](../create-verification-skill/SKILL.md#choose-the-verification-depth) when examples leave consequential behavior untested.
- **Deployment.** Check configuration, environment compatibility, migration and integration behavior, and smoke-test the deployed revision when the project supports it.
- **Release.** Identify how exposure is controlled, which signals gate further rollout, and the criteria and procedure for rollback. Use the project's progressive delivery mechanisms when available and authorized.
- **Post-release.** Use observations from the running version in the named environment, such as logs, metrics, traces or incident signals over the relevant window. Local tests, CI and config inspection support a readiness assessment. Claims about production behavior require actual production observations.

For a production-readiness decision, assess the failure modes the change introduces or amplifies. Consider diagnosability, failure handling, timeout and retry behavior, idempotency, concurrency, resource use, compatibility, data integrity, migration safety and recovery. Use project criteria and report what evidence is still needed. An assessment can run before deployment. Deploying, changing traffic or flags, modifying operational configuration, or running production load or chaos experiments requires explicit authorization for that action and environment.

## Report observed results

For each check, report the behavior or requirement, command or observation, environment and revision when applicable,
result and limitations. Use **PASS** for a check whose expected result was observed, **FAIL** for an observed failure,
**NOT RUN** for a check that could not be completed, and **NOT APPLICABLE** when the check does not apply. Include the
reason for the last two and report any inconclusive attempt. For outstanding checks, name the prerequisite and residual
risk. A required check marked FAIL or NOT RUN keeps the corresponding requirement open. A plan or a result at another
layer cannot close it. Share evidence in the conversation by default and omit secrets and sensitive telemetry.
