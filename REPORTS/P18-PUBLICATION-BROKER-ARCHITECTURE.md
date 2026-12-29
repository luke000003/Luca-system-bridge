# REPORT P18 — Publication Broker Architecture & Offline Prototype

- Date: 2026-12-28
- Task commit verified: 782df40fc99f3df9093e2e4ae95d2b22b93469a1, parent 12790e4b (P17 report, matches expected), blob 2ae8453acb7f6cb445a14d9f5cb52a53df90b2c6
- Verdict: offline prototype PASS; approval-free publication in current environment NOT available; live steps blocked pending Luca authorizations. Hook DISABLED, G3 NOT AUTHORIZED, no credentials created.

## Architecture
Agent -> broker API (versioned JSON: repo, branch, path, content, task_id, task_commit, expected_parent, idempotency_key) -> policy validator -> fake sink in P18, future GitHub App identity held only by broker. States RECEIVED/VALIDATING/REJECTED/READY_TO_PUBLISH/PUBLISHING/PUBLISHED/UNKNOWN/FAILED. Agent never receives credential. UNKNOWN reconciles read-only, never blind retry.

## Policy enforced in prototype
Exact repo/branch allowlist, REPORTS/*.md only, traversal rejected, size/type limits, secret markers rejected, task binding required, stale parent rejected, duplicate idempotency returns prior result, audit without body. Regex scanning is not guarantee of secret absence; layered scanners + fail-closed required live.

## Tests, 3 consecutive runs seed 18 exit 0
11/11 PASS each: valid, duplicate, TASKS rejected, wrong repo/branch, traversal, secret, stale parent, missing binding, audit redaction, no network/subprocess/env static. NOT_RUN: symlink/unicode live filesystem, scanner-error injection, fake timeout UNKNOWN, concurrent lease in broker.

## Files (Muse-reported)
broker.py 8f206f2c20e7cb63cdd06446d279b3a1199b33ca24eeae981fe881aae33f6f12; test_broker.py 5e51145c747ff7157dcd9d77eb618d881e07e6af25c6784b892b3827222ff7cf; installed hook d5495c09666e8b325abee9776034758d1fa86d19477e972c56734f24bad6231d unchanged disabled.

## Future authorizations required
Identity creation, secret storage, branch ruleset decision, broker deployment, G3, first supervised live publication, revocation drill. Rollback: delete staging broker, revoke identity, disable hook.

## Publication
This report via existing approved route, one approval, not approval-free. Commit/parent/blob in delivery after read-back. Offline tests do not prove production security.

PAPER €0. Hook DISABLED. No new credentials. G3 NOT AUTHORIZED.
