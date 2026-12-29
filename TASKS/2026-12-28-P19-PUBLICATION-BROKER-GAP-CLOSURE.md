# TASK P19 — PUBLICATION BROKER FINAL OFFLINE GAP CLOSURE

- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- State: READY
- Mode: PAPER €0 / isolated staging only
- Expected branch: bridge/p01-operationalization
- Expected parent: b7c35a653627240a321092b36e6de093034867e4
- Authorization: P19 offline staging implementation and tests only. No live integration authorization.

## Objective

Close the four explicit P18 broker gaps before considering any live integration:
1. symlink and Unicode/path-confusable handling;
2. scanner failure and fail-closed behavior;
3. timeout-after-write / UNKNOWN reconciliation;
4. concurrent broker lease, fencing and stale-owner rejection.

Do not expand scope into deployment or live GitHub access.

## Mandatory invariants

- PAPER €0. No purchases, paid services, new providers or external infrastructure.
- Hook bridge-github-task-watch remains DISABLED and byte-for-byte unchanged.
- G3 remains NOT AUTHORIZED.
- No GitHub App, PAT, deploy key, token, private key or other credential creation or access.
- No Secure Vault changes, permission changes, branch rulesets/protection changes, broker deployment, live network calls, webhook, Actions runner, polling, worker wake or unattended publication.
- Do not modify Champion, production, betting systems, databases, historical records or unrelated repository files.
- Keep all prototype code and test artifacts in Muse's private isolated staging workspace. Publish only a sanitized Markdown report via the existing approved GitHub route.
- Never put secrets, credentials, personal data, raw payloads or private workspace code in the public report.

## Work package A — Path, symlink and Unicode defenses

Implement and test fail-closed path validation for:
- symlink at target, parent, and intermediate path;
- symlink swap / TOCTOU-resistant handling where applicable;
- .., absolute paths, backslashes, alternate separators and encoded traversal;
- Unicode normalization variants, homoglyph/confusable characters, zero-width and bidirectional controls;
- case-folding and extension tricks;
- hidden files, nested paths outside exact allowlist, path aliases.

The only accepted target remains exact repository luke000003/Luca-system-bridge, branch bridge/p01-operationalization, and REPORTS/*.md with a single safe filename segment. No directory creation outside the isolated temp workspace.

## Work package B — Scanner failure behavior

Add deterministic scanner interface and fault injection:
- scanner unavailable, exception, timeout, malformed result, partial result, and explicit error;
- any scanner error or uncertainty must reject/block publication;
- no fallback to permissive regex-only success;
- verify logs/audit redact body and matched secret values;
- include positive and negative fixtures without using real credentials.

Document scanner limitations. Do not claim perfect secret detection.

## Work package C — Timeout / UNKNOWN semantics

Using fake sink only, simulate:
- timeout before write;
- timeout after sink commit but before acknowledgement;
- acknowledgement lost;
- read-back returns matching commit;
- read-back confirms no write;
- read-back unavailable or ambiguous;
- duplicate replay with same idempotency key;
- same key with changed payload must reject.

Rules:
- UNKNOWN triggers read-only reconciliation only.
- Never blind-retry after ambiguous write.
- If read-back proves commit exists, mark PUBLISHED and do not write again.
- If read-back proves no commit and parent is unchanged, mark retry-eligible but do not perform retry automatically in this phase.
- If state remains ambiguous, remain UNKNOWN and stop.
- Persist enough redacted state to recover safely.

## Work package D — Concurrent lease / fencing

Implement and test:
- two or more concurrent publishers for same task/idempotency key;
- exactly one lease owner;
- owner token/generation fencing;
- expired lease reacquisition;
- stale owner cannot publish, renew, release or overwrite newer state;
- lease renewal and expiry boundary;
- process crash/restart around lease transitions;
- deterministic clock injection and race tests.

Use threads/processes only within isolated local tests. No external service.

## Work package E — End-to-end and regression

Run the full P18 and P19 suite at least three consecutive times with fixed seeds and record:
- per-suite counts and exit codes;
- deterministic repeatability;
- failure injection coverage;
- static inspection for network, subprocess, shell, credential/environment access;
- repository/branch/path policy enforcement;
- audit redaction;
- idempotency and expected-parent behavior;
- no hook/registry/state changes.

Add tests for malformed inputs, oversize payloads, binary/non-UTF8 content, scanner errors, corrupted state and partial writes. All uncertainty must fail closed.

## Deliverables

1. Private staging implementation and tests, with SHA-256 hashes.
2. Test matrix: case, expected result, observed result, status, run ID.
3. Three-run summary with exact counts and exit codes.
4. Static boundary review and explicit NOT_RUN list.
5. Rollback/removal instructions for staging artifacts only.
6. Sanitized report at REPORTS/P19-PUBLICATION-BROKER-GAP-CLOSURE.md.

## Completion criteria

P19 may be called PASS only if all required offline tests pass in three consecutive runs, no critical gap remains in the four work packages, and no forbidden boundary is crossed. Otherwise verdict PARTIAL or BLOCKED with exact residuals. Do not downgrade NOT_RUN to PASS.

## Explicitly out of scope

No live GitHub write through broker, no credentials, no identity creation, no secret storage setup, no ruleset, no deployment, no G3, no hook enablement, no first live publication, no revocation drill, no removal of human approval. These require separate explicit Luca authorization after review of P19 evidence.

## Final status required

PAPER €0. Hook DISABLED. G3 NOT AUTHORIZED. No credentials. No live publication. Champion/production/betting untouched.
