# TASK P20 — BROKER SECURITY RESIDUALS FINAL OFFLINE CLOSURE

- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- State: READY
- Mode: PAPER €0 / isolated staging only
- Expected branch: bridge/p01-operationalization
- Expected parent: 3757b00f1b9ca3115cfb53f10cece2b8ef052171
- Authorization: P20 offline implementation and testing only. No live integration authorization.

## Mission

Close the concrete residuals recorded in P19. Avoid another broad redesign. Make minimal, targeted changes to the existing private broker prototype and tests.

## Scope 1 — Hidden filenames and strict path policy

- Reject all hidden filenames, including REPORTS/.hidden.md.
- Accept only one non-hidden filename segment ending exactly in .md under REPORTS/.
- Reject leading/trailing dots or spaces, control characters, bidi controls, zero-width characters, Unicode normalization changes, confusables where safely detectable, alternate separators, traversal, absolute paths, case tricks and encoded aliases.
- Exact repo and branch allowlist remain unchanged.
- Add regression tests proving the P19 hidden-file bypass is closed.
- Do not silently normalize an unsafe path into an accepted path; reject it.

## Scope 2 — Symlink and filesystem race tests

- Test symlink at target, parent and intermediate components in isolated temporary directories.
- Test symlink replacement/race between validation and use.
- Use safe filesystem primitives and no-follow semantics where available.
- If the platform cannot guarantee race resistance, explicitly fail closed and document the limitation.
- Do not claim TOCTOU protection based only on string/path checks.

## Scope 3 — Scanner fail-closed interface

- Add deterministic scanner adapter contract.
- Test scanner unavailable, exception, timeout, malformed response, partial response and explicit error.
- Any uncertainty or scanner failure must block publication.
- No permissive fallback.
- Audit must redact content and matched values.
- Use synthetic secret markers only; never use real credentials.

## Scope 4 — Fake-sink timeout and UNKNOWN recovery

- Exercise timeout before write, after sink commit but before acknowledgement, lost acknowledgement, matching read-back, confirmed absence, unavailable read-back and ambiguous read-back.
- UNKNOWN must perform read-only reconciliation only.
- Never blind-retry.
- Same idempotency key with changed payload must reject.
- If commit is proven, mark PUBLISHED and do not write again.
- If absence is proven and expected parent unchanged, mark retry-eligible but do not execute retry in P20.
- If ambiguous, remain UNKNOWN and stop.

## Scope 5 — Concurrent same-key stress

- Run concurrent publishers for the same task/idempotency key with deterministic synchronization.
- Prove exactly one active lease owner.
- Test generation fencing, expiry, reacquisition and stale owner rejection for publish/renew/release.
- Include repeatable stress runs and process restart where practical.
- Any uncertain state fails closed.

## Regression and evidence

- Run P18, P19 and P20 suites three consecutive times with fixed seeds.
- Record exact per-suite test counts, failures, exit codes and run identifiers.
- Add a test matrix for every residual listed above.
- Static inspect for network, subprocess, shell and credential/environment access.
- Verify hook registry, installed hook hash and enabled state remain unchanged; do not activate or invoke the hook.
- Keep code and fixtures in private isolated staging only.
- Publish only a sanitized report at REPORTS/P20-BROKER-SECURITY-RESIDUAL-CLOSURE.md using the existing approved GitHub publication route.

## Hard boundaries

- PAPER €0. No purchases, paid services or new providers.
- No live GitHub broker writes, credentials, GitHub App, PAT, deploy key, private key or Secure Vault changes.
- No permissions, rulesets or branch-protection changes.
- No deployment, polling, webhook, Actions runner, worker wake or unattended publication.
- Hook bridge-github-task-watch remains DISABLED and unchanged.
- G3 remains NOT AUTHORIZED.
- No changes to Champion, production, betting systems, databases or historical records.
- No publication without the existing approval route.

## Completion rule

PASS only if every required P20 test is executed and passes in all three runs, including closure of the hidden-file bypass and meaningful filesystem/scanner/UNKNOWN/concurrency tests. Otherwise report PARTIAL or BLOCKED with exact residuals. Do not mark NOT_RUN as PASS.

## Final status

PAPER €0. Hook DISABLED. G3 NOT AUTHORIZED. No credentials. No live publication. Champion/production/betting untouched.
