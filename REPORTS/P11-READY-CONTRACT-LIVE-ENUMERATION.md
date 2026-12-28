# REPORT P11 — READY Contract & Live Commit Enumeration

- Date: 2026-12-28, enumeration 20:15:11Z
- Task commit verified: d937d3bf2fe2ed4702b03b0c8a5e45863bab142c, parent 8c9d262e (P10 report), path TASKS/2026-12-28-P11-READY-CONTRACT-LIVE-ENUMERATION.md, blob d6ea8600835639ba6a8b78cc7370432385a77c75
- Verdict: PASS for G2 validation scope (hook DISABLED, G3 NOT AUTHORIZED)

## Live enumeration (live evidence)
- GET compare/8c9d262e...bridge/p01-operationalization: HTTP 200, ahead 1, commits [d937d3bf P11 task], files [TASKS/P11 added]. Single page, no pagination needed.
- Wider real range compare/ce50a99f...HEAD: HTTP 200, ahead 3 chronological: df76fcae P10 task, 8c9d262e P10 report, d937d3bf P11 task; files TASKS/P10 added, REPORTS/P10 added, TASKS/P11 added. No fabricated commits.

## Detector classification (real range)
- df76fcae TASKS/P10: BLOCKED missing_READY (no exact header) — correct.
- 8c9d262e REPORTS/P10: ignored, path not candidate — correct.
- d937d3bf TASKS/P11 with exact "- State: READY": PENDING candidate, idempotency key repo+branch+path+sha — correct. Classification only, no wake/execution.
READY is eligibility only, not authorization beyond task boundary; message alone never eligible.

## Synthetic matrix
Hardened suite rerun 13/13 PASS exit 0: multiple, task+report, unrelated task: message, deletion, rename, missing READY, injection, dedupe, overflow>20 queued, ACK ordering, replay, crash-after-persist. Pagination/error fixtures (403/5xx/timeout/malformed) are design-level in draft, NOT_RUN against live API (no rate-limit stress per task).

## Private files (Muse-reported, hashes recomputed)
bridge_hook_hardened.py fd0144397d90402bfd197e2c21f959a6d0747b4416662a85c100cf911cdcc425; test_hardened.py b34fcda5782dd4441981c7788c11eec677d16831f0dc2576fbc370615e8b1d59; installed hook d5495c09666e8b325abee9776034758d1fa86d19477e972c56734f24bad6231d unchanged.

## Concurrency/crash/ACK
Synthetic: pending persisted before delivery by design, ACK before DELIVERING rejected, replay PENDING/DELIVERING idempotent. Live runtime concurrency NOT_RUN.

## Live state untouched
Hook enabled=false before/after, registry unchanged, no state file before/after, no polling/wake/worker.

## NOT_RUN / limitations
Live pagination beyond one page, live 403/5xx/timeout, concurrent pollers, ChatGPT-side polling UNKNOWN.

## Publication
Single push_files, one approval; commit/parent/blob in delivery after read-back.

PAPER €0. G2 only. Hook DISABLED. G3 NOT AUTHORIZED.
