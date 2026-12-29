# TASK P11 — READY Contract & Live Commit Enumeration Validation

- State: READY
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- Date: 2026-12-28 (Europe/Rome)
- Repository: luke000003/Luca-system-bridge
- Branch: bridge/p01-operationalization
- Mode: PAPER €0 / SHADOW / READ-ONLY LIVE API
- Authorization: manual execution of this task only; G2 validation scope only.
- Hook: MUST REMAIN DISABLED.
- G3: NOT AUTHORIZED.

## Objective

Resolve the P10 READY-header gap and validate the hardened detector against a real multi-commit GitHub history range without enabling the hook, polling, waking a worker, or mutating hook state.

## Required work

1. Read this task from GitHub and record its exact commit SHA, parent, path, and blob.
2. Validate the strict READY contract:
   - This task contains the exact header `- State: READY`.
   - A task without that exact header must be BLOCKED as missing_READY.
   - READY is eligibility metadata only; it is not permission to exceed this task's explicit authorization boundary.
   - Commit message text alone must never make a commit eligible.
   - Only added/modified files under `TASKS/*.md` are candidates. REPORTS, PATCHES, docs, deletions, and renames must not trigger execution.
3. Perform read-only GitHub API enumeration of a real commit range from the recorded P10 report commit (8c9d262e1eb0433c0a0841c3eb14f77dcb44a537) through current branch HEAD. Follow pagination as needed; record every page, response status, commit SHA, parent SHA, and changed paths relevant to the detector. Do not fabricate intermediate commits or substitute synthetic history for live history.
4. Evaluate the detector decision for each real commit using the strict path and READY rules. Do not execute any discovered task. This is classification only.
5. Exercise synthetic fixtures separately for: missing READY, malformed READY, duplicate commit, duplicate task key, unrelated commit message with TASKS change, task-like commit message without TASKS change, deletion, rename, overflow (>20 commits), and chronological ordering.
6. Review the hardened helper and test harness in the private Muse workspace. Report exact paths and SHA-256 values. Run the existing synthetic suite and report commands, exit codes, and test names/results. Do not claim independent verification of private files beyond what was actually performed.
7. Test pagination/error handling using deterministic local fixtures for HTTP 403/rate-limit, transient 5xx, timeout, malformed response, and page-boundary continuation. Do not stress GitHub or intentionally exhaust rate limits.
8. Test concurrency, crash/restart, pending replay, and ACK ordering in an isolated temporary test directory with synthetic state only. No live hook state may be read or changed. Prove that pending work is persisted before delivery and that no ACK is written before successful read-back.
9. Compare expected state before/after. No live state file may be created or changed.

## Strict safety boundaries

- Do NOT enable, install, replace, run, schedule, or daemonize the hook.
- Do NOT perform polling or any wake/worker execution.
- Do NOT seed or mutate live hook state or registry.
- Do NOT change permissions, settings, branch protection, repository visibility, or persistent Allow.
- Do NOT use credentials, tokens, cookies, or private data in reports.
- Do NOT modify main, bridge/setup, Champion, production, ledger, or any betting-related system.
- Do NOT merge, deploy, publish code changes, or make purchases.
- Do NOT treat READY as authorization for G3 or any broader execution.
- If any result is ambiguous, mark UNKNOWN/BLOCKED and stop; never blindly retry a write.

## Publication

Publish exactly one sanitized report:
`REPORTS/P11-READY-CONTRACT-LIVE-ENUMERATION.md`

Use one batched `push_files` operation if available and the normal approval flow. Do not publish private code, secrets, raw credentials, or sensitive data. If publication outcome is UNKNOWN, read back branch HEAD and the target path before any retry.

## Required report structure

- Verdict: PASS / PARTIAL / BLOCKED / FAILED
- Task commit and blob verification
- Live branch HEAD and enumeration window
- API endpoints, page count, response statuses, timestamps, and pagination evidence
- Real commits enumerated with changed paths and detector classification
- READY contract results
- Synthetic test matrix with commands, exit codes, and outcomes
- Private helper/test file paths and SHA-256 values (Muse-reported)
- Concurrency/crash/replay/ACK evidence
- Live hook/registry/state: confirm not touched; hook remains disabled
- Explicit NOT_RUN items and limitations
- Publication commit, parent, blob, and read-back result

## Completion criteria

P11 can be PASS only if real multi-commit enumeration is complete and chronological, all detector classifications are explainable, READY semantics are strict, all synthetic/error/recovery tests pass, and no live hook state or configuration changes occur. Otherwise report PARTIAL/BLOCKED with exact gaps.

PAPER €0. G2 only. Hook DISABLED. G3 NOT AUTHORIZED.
