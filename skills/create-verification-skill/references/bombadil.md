# Bombadil

Use this reference after [choosing verification depth](../SKILL.md#choose-the-verification-depth). The consuming project owns its properties, specification, test data, environment, and CI. Record the trigger, prerequisites, exact command, and evidence location in its verification skill.

## Install on demand

This reference uses Bombadil **v0.8.0**. The release and npm package provide binaries for Linux (x64, arm64) and macOS (arm64). Download the matching [release executable](https://github.com/antithesishq/bombadil/releases/tag/v0.8.0) into a scratch directory, verify its published digest, and make it executable with `chmod +x`. Invoke it by its path. A project can also pin the version with `npm install --save-dev --save-exact @antithesishq/bombadil@0.8.0` and invoke the local binary through an npm script. The npm package includes TypeScript types. See [upstream installation](https://antithesishq.github.io/bombadil/browser/2.1-installation.html) for other options.

- **Browser** drives DOM-based web apps with Chrome or Chromium. Use `--headless` on a headless runner and set `CHROME` to select an installed executable.
- **Terminal** drives interactive stdin and terminal output in a PTY. Upstream marks this driver experimental.

Check the executable version and driver prerequisites before running. If the tool, platform, or isolated environment is unavailable, name the missing prerequisite, record the check as skipped, and continue with the project's existing verification.

## Specify and run

1. State the invariant in user terms and identify the visible signal that can falsify it. In a JavaScript or TypeScript module, use the driver's `extract` API to read state, export a named property with `always` from `@antithesishq/bombadil`, and export action generators using the driver API. Select any default actions explicitly and constrain generated actions to the intended scope. Confirm the relevant states are reached and show the property failing on a deliberately broken variant. See the specification API for the [browser](https://antithesishq.github.io/bombadil/browser/3-specification-language.html) or [terminal](https://antithesishq.github.io/bombadil/terminal/3-specification-language.html).
2. Point generated actions at a disposable, non-production instance with test data and credentials. Use a fresh process or profile and isolate dependencies, including external side effects. Treat browser navigation rules as exploration bounds and isolate network access separately.
3. Set `--time-limit` and `--exit-on-violation`. Give `--output-path` a fresh filename in an existing scratch directory. For example, with a local browser target and the project's spec, run `bombadil browser test --headless --time-limit 30s --exit-on-violation --output-path ./browser.trace http://127.0.0.1:3000 ./specification.ts`. For terminal syntax, follow the counter example below. Apply a separate runner or job deadline to bound setup, replay, and cleanup.

## Inspect, replay, and report

- Keep the command, tool version, app and spec revisions, setup and seed data, property name, run limit, stop reason, and trace. Use `bombadil trace <file>` and add `--screen` for terminal output. For browser traces, `bombadil browser inspect <file>` shows transitions and screenshots. Use synthetic data and check traces for sensitive content before sharing.
- Distinguish setup errors, stalls, and runner deadlines from property violations. The browser test exits 2 for a violation. In v0.8.0, terminal tests return 1 for both violations and tool errors, despite the manual's general exit-code table. Confirm the named violation in the log and trace. Check that actions ran and the invariant was observed before reporting a clean sample.
- Replay with `--reproduce <trace-file>` using the same build, spec, options that affect behavior, and starting state. Use a fresh output file. For browser replay, omit `--time-limit` and `--exit-on-violation`. Report whether the same property failed, and record divergence if replay fails. Keep a focused regression check when the sequence can be reduced to one. See [upstream replay and inspection](https://antithesishq.github.io/bombadil/browser/4-workflows.html).

## Optional CI

Use a separate opt-in job in the consuming project. Start and health-check the isolated target, pin the tested CLI version, set a job timeout longer than the Bombadil limit, and upload the trace and log even on failure. Use the CLI directly or [the upstream GitHub Action](https://github.com/antithesishq/bombadil-action/tree/v2) with an explicit `version`, `driver`, `specification`, `time-limit`, `exit-on-violation`, and `output-path`. Set `origin` for browser or `command` for terminal.

## Terminal example

The [counter](bombadil-example/counter.sh) accepts `up` and `down`. The [specification](bombadil-example/specification.js) generates those commands and checks that the displayed count stays non-negative. `--broken` disables the lower bound. This example needs Bash and Bombadil v0.8.0 and uses an isolated PTY with in-memory state.

From the `bombadil-example` directory next to this file, set `BOMBADIL` to the executable's absolute path and run the commands in order. The broken and replay commands are expected to exit 1. Run them individually if your shell stops on errors.

```sh
traces=$(mktemp -d)

"$BOMBADIL" terminal test --specification ./specification.js \
  --time-limit 2s --exit-on-violation --output-path "$traces/good.trace" \
  -- ./counter.sh

"$BOMBADIL" terminal test --specification ./specification.js \
  --time-limit 5s --exit-on-violation --output-path "$traces/broken.trace" \
  -- ./counter.sh --broken

"$BOMBADIL" trace --screen "$traces/broken.trace"

"$BOMBADIL" terminal test --specification ./specification.js \
  --time-limit 5s --reproduce "$traces/broken.trace" --output-path "$traces/replay.trace" \
  -- ./counter.sh --broken
```

Expect the healthy run to end at its time limit with exit 0. The broken trace should show `down` at zero, `count=-1`, and `nonNegativeCount` failing. If a sample misses the violation, run another 5-second trial with a fresh trace filename. Replay should report that same property and value.
