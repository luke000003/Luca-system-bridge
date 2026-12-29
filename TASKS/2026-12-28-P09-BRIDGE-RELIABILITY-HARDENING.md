# TASK P09 — PRODUCTION-GRADE BRIDGE RELIABILITY HARDENING (STAGING ONLY)

- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- Repository: luke000003/Luca-system-bridge
- Branch: bridge/p01-operationalization
- Mode: PAPER €0 / isolated staging / hook remains DISABLED / G3 NOT AUTHORIZED

## Mission objective

Harden the ChatGPT -> GitHub -> Muse -> GitHub -> ChatGPT workflow so it can reliably support Luca's daily work with minimal manual coordination, without broad permissions, unsafe autonomous execution, lost tasks, duplicate work, or false claims of verification.

This is a reliability and operational-readiness mission, not permission to activate the hook.

## Current baseline to preserve

- P06 batch publication: one push_files operation/one human approval per task publication.
- P07: Muse hook polling public branch every 900 seconds, currently disabled.
- P08: hook script sha256 d5495c09666e8b325abee9776034758d1fa86d19477e972c56734f24bad6231d; enabled=false.
- P08 weaknesses: commit-message-only filter; HEAD-only detection can miss intermediate task commits; state seeded before wake acknowledgement; READY validation deferred to worker.
- G3 enable is NOT AUTHORIZED.
- No verified ChatGPT-side automatic polling exists.
- Branches main and bridge/setup are not protected; do not change this.
- Preserve all governance constraints and all existing production/project data.

## Authorized scope

1. Read and reconcile GOVERNANCE.md, ARCHITECTURE.md, SECURITY.md, P03-P08 tasks/reports and current hook/helper source.
2. Inspect the installed hook configuration and code read-only before proposing edits. Recompute baseline hashes.
3. In an isolated private workspace, prepare a hardened replacement draft and tests. Do not edit the active hook registry or replace the installed hook.
4. Implement and test deterministic event discovery:
   - Track last successfully acknowledged commit SHA.
   - Enumerate every commit between last_seen and current HEAD in chronological order, with bounded pagination and explicit maximum batch size.
   - Inspect changed file paths per commit; only TASKS/*.md additions/updates may become candidate task events.
   - Ignore REPORTS/, PATCHES/, README/docs, and unrelated commits regardless of commit message.
   - Validate exact task path, task ID, branch, commit ancestry, and READY state using a strict machine-readable task header or an explicitly documented parser. If current task format cannot support reliable READY validation, report the gap and propose a backward-compatible format; do not silently infer READY.
   - Reject deleted tasks, renamed paths, malformed metadata, stale base commits, duplicate task IDs, duplicate source commits, and unexpected branch/ancestry.
5. Implement crash-safe delivery state:
   - Separate DISCOVERED, PENDING, DELIVERING, ACKNOWLEDGED, BLOCKED, FAILED.
   - Persist pending event before delivery.
   - Never mark ACKNOWLEDGED before a positive wake acknowledgement.
   - On restart, replay pending events idempotently.
   - Use stable idempotency key = repository + branch + task path + source commit SHA.
   - Use an atomic/transactional state write with temp file + fsync + rename, or prove an equivalent safe mechanism supported by the runtime.
   - Handle partial delivery and UNKNOWN outcomes by reconciliation, never blind retry.
6. Implement bounded operational controls:
   - Poll interval remains 900 seconds in draft; do not run it.
   - Network timeout and bounded retries only for safe reads.
   - Backoff on rate limits/errors; fail closed and retain pending state.
   - Maximum commits/tasks processed per cycle; overflow must remain queued, never silently dropped.
   - Lease/lock prevents concurrent workers; stale lease recovery is deterministic.
   - Clock-independent logic where possible; no reliance on local wall-clock for event ordering.
7. Validate the worker handoff:
   - Worker receives task ID, exact source commit, path, branch, governance constraints, and idempotency key.
   - Worker reads task from GitHub and verifies source commit before execution.
   - Worker must reject prompt injection or instructions conflicting with governance.
   - Worker may perform only task-authorized scope.
   - Writes remain human-approved and use P06 batching.
   - No real-world external actions, money, production changes, credentials, or destructive operations.
8. Add observability:
   - Structured sanitized event log with timestamps, event IDs, state transitions, reasons, source commit, and outcome.
   - No tokens, credentials, cookies, personal data, raw sensitive project data, or full untrusted task payloads in logs.
   - Health/status summary: last poll result, last seen SHA, pending count, acknowledged count, blocked count, last error class.
9. Prepare fault-injection tests covering at least:
   - multiple task commits between polls;
   - task followed by report before poll;
   - unrelated commit with "task:" in message;
   - task path added/updated vs report/docs path;
   - task deletion/rename;
   - malformed task metadata / missing READY;
   - stale or wrong base commit;
   - duplicate task/commit;
   - crash before pending persist;
   - crash after pending persist but before wake;
   - crash after wake but before ACK persist;
   - restart with pending event;
   - unknown wake result;
   - concurrent pollers / stale lease;
   - rate limit / timeout / malformed API response;
   - pagination / batch overflow;
   - prompt injection and out-of-scope task.
10. Run tests only locally against synthetic fixtures. No live polling, no network-trigger test, no active registry write. Clearly distinguish test results from live integration evidence.
11. Provide a daily operating model for Luca:
   - how ChatGPT creates one task;
   - how Muse detects/executes it after a future separately authorized activation;
   - how one batched report is published;
   - how ChatGPT verifies commit, parent, blob, report read-back and branch refs;
   - what Luca must approve;
   - what happens on failure, UNKNOWN, or no response.
12. Include a failure-mode table with severity, detection, recovery, data-loss risk, and whether manual intervention is required.
13. Prepare exact activation and rollback runbooks for future gates G2/G3/G4, but do not execute them.
14. Publish one sanitized report at REPORTS/P09-BRIDGE-RELIABILITY-HARDENING.md using one push_files operation if available. Use the P06 batching mechanism. If unavailable, report the limitation.
15. Read back the report and record commit, parent, blob, and verified file SHA/manifest where available.

## Explicit prohibitions

- Do NOT enable or run bridge-github-task-watch.
- Do NOT poll the branch or perform live trigger tests.
- Do NOT edit the active hook registry, replace the installed hook, create schedules, cron, webhooks, GitHub Actions, or background processes.
- Do NOT change Muse/GitHub permissions, connector grants, approval defaults, branch protection, repository visibility, or account settings.
- Do NOT select persistent Allow / Always Allow / Trust.
- Do NOT create/request/store credentials, tokens, cookies, secrets, or authentication state.
- Do NOT incur costs or add paid services/providers/hosting.
- Do NOT edit main or bridge/setup; do not merge.
- Do NOT access, modify, move, delete, or promote LUCA SYSTEM production data, Champion, historical records, databases, odds, ledger, or betting systems.
- No bookmaker access, scraping, betting, money movement, or external side effects.
- No writes outside REPORTS/ and PATCHES/ on bridge/p01-operationalization.
- No claims of daily autonomous ChatGPT operation: ChatGPT-side polling is currently UNKNOWN.

## Acceptance criteria

- Baseline installed hook remains unchanged and disabled.
- Hardened replacement exists only as isolated draft files.
- Event discovery cannot miss intermediate commits within documented pagination/bounds; overflow is retained and visible.
- False wake from commit message alone is eliminated.
- Pending events survive crashes and are replayed idempotently.
- ACK state cannot precede positive wake acknowledgement.
- READY, task identity, branch, ancestry, and governance are validated deterministically.
- All fault-injection tests have individual results and reproducible commands.
- No live trigger, active polling, settings change, permission expansion, or production access occurs.
- Daily operating model and human approval points are explicit.
- Report read-back and commit chain are verified.
- Verdict distinguishes VERIFIED, PARTIAL, UNKNOWN, BLOCKED, NOT_RUN, FAILED.
- Any unsupported runtime capability is stated, not simulated or invented.

## Required report sections

1. Executive verdict and exact readiness boundary.
2. Baseline code/config hashes and confirmation hook remains disabled.
3. Architecture and event/state machine.
4. Event discovery and pagination design.
5. Crash-safe pending/ack protocol.
6. Worker handoff and governance validation.
7. Fault-injection test matrix with commands/results.
8. Failure-mode and recovery table.
9. Daily operating model and Luca approval checkpoints.
10. Future G2/G3/G4 activation and rollback runbooks (not executed).
11. Security, privacy, permissions, cost, and limitations.
12. Publication commit, parent, blob, read-back.
13. Actions explicitly NOT performed.

## Stop conditions

Stop and report BLOCKED if safe implementation requires modifying the active hook, changing permissions/settings, adding credentials, using paid services, activating polling, touching protected project data, or writing outside the authorized bridge paths. Do not request expanded permissions automatically. Await Luca's explicit decision for any scope change.

Final target: reliable daily task handoff design, crash-safe and least-privilege, prepared and tested offline; hook stays DISABLED and G3 remains NOT AUTHORIZED.
