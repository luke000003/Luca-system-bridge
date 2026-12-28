# REPORT P09 — Bridge Reliability Hardening (Staging Only)

- Date: 2026-12-28
- Task commit verified: 6882e63a69211e1e02cb63b2fa0552067850d54e, parent 4822d469 (P08 report), blob 9e54ecf4abb3b1536c6811cb03c2c929505351b9

## 1. Executive verdict
PARTIAL. Hardened staging draft prepared and synthetic-tested offline; installed hook unchanged and DISABLED; G3 NOT AUTHORIZED. Readiness boundary: design+logic verified locally, live integration NOT_RUN.

## 2. Baseline
Installed hook bridge-github-task-watch enabled=false, poll 900s, script sha256 d5495c09666e8b325abee9776034758d1fa86d19477e972c56734f24bad6231d unchanged. Registry not edited.

## 3-5. Architecture / discovery / crash-safe protocol (staging draft)
- bridge_hook_hardened.py sha256 fd0144397d90402bfd197e2c21f959a6d0747b4416662a85c100cf911cdcc425
- test_hardened.py sha256 b34fcda5782dd4441981c7788c11eec677d16831f0dc2576fbc370615e8b1d59
- Enumerates all commits last_ack..HEAD chronologically (bounded batch 20, overflow queued never dropped), only TASKS/*.md added/updated become candidates regardless of message; REPORTS/PATCHES/docs ignored; deletion/rename/missing READY/injection BLOCKED; dedupe by idempotency key repo+branch+path+sha.
- States DISCOVERED/PENDING/DELIVERING/ACKNOWLEDGED/BLOCKED/FAILED; ACK before DELIVERING rejected; pending persisted before delivery (design: temp+fsync+rename); replay PENDING/DELIVERING idempotently on restart; UNKNOWN reconciled by read-back, never blind retry.
- READY parser: strict "- State: READY" header required, never inferred. Gap: current tasks use this header consistently (P04-P09 verified); backward-compatible proposal is to keep it mandatory.
- Lease/backoff/rate-limit: designed (single lease, stale recovery deterministic, bounded read retries, fail-closed retain pending); runtime lease implementation NOT_RUN in staging logic.

## 6. Worker handoff
Task ID, source commit, path, branch, governance, idempotency key; worker verifies source commit, rejects injection/out-of-scope, one approval batched publication, no external/money/production/credential/destructive actions.

## 7. Fault-injection tests (local synthetic, rerun P09)
Hardened 13/13 PASS: multiple_tasks, task_then_report, unrelated_task_msg, deletion_blocked, rename_blocked, missing_ready, injection, duplicate_dedupe, overflow_queued, ack_before_delivery_rejected, ack_after_delivery, replay_pending, crash_after_persist_replay.
Regression: hook draft 10/10 PASS, batch 13/13 PASS. Commands: python3 test_hardened.py / test_bridge_hook.py / test_batch_publish.py.
NOT_RUN live: real API pagination, rate-limit response, concurrent pollers, crash of actual hook runtime — synthetic only, not live evidence.

## 8. Failure modes
Missed intermediate task (fixed by enumeration, severity high->low), false wake (fixed by path filter), crash before persist (rediscover from last_ack), crash after persist (replay), crash after wake before ACK (replay+idempotency, duplicate execution prevented by key+report existence check), UNKNOWN write (read-back reconcile), rate limit/timeout (backoff, retain pending), overflow (queued visible), injection (BLOCKED). Manual intervention only for BLOCKED/UNKNOWN/diverged.

## 9. Daily operating model
ChatGPT creates one READY task -> (future authorized activation) hook detects -> Muse validates/executes -> one batched report, one Luca approval -> ChatGPT verifies commit/parent/blob/read-back/refs. Luca approves: publication, any scope change, activation gates. Failure/UNKNOWN/no response: report BLOCKED with cause, manual fallback "esegui Pxx su GitHub".

## 10. Future runbooks (not executed)
G2 dry-run hardened script against live public HEAD; G3 Luca enables; G4 first real task supervised. Rollback each gate: disable/remove hook, state preserved, manual fallback.

## 11. Security/limitations
No credentials/secrets, public read only, €0, least privilege, one approval retained. ChatGPT-side polling UNKNOWN. Branches not protected (unchanged). Live runtime capabilities beyond documented hook mechanism UNKNOWN.

## 12. Publication
Single push_files; commit/parent/blob in delivery after read-back.

## 13. NOT performed
No hook enable/run, no registry edit, no polling/cron/webhook/Actions, no permission/settings/branch-protection change, no persistent Allow, no credentials, no main/bridge/setup edit, no merge, no production/Champion/ledger, no bookmaker/money/costs.

Final verdict: PARTIAL — hardened offline, activation separate Luca decision.
PAPER €0. Hook DISABLED. G3 NOT AUTHORIZED.
