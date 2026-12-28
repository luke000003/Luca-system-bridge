# TASK P06 — BRIDGE BATCHED PUBLICATION & HANDOFF HARDENING

- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- Repository: luke000003/Luca-system-bridge
- Branch: bridge/p01-operationalization
- Mode: PAPER €0 / isolated staging / read-only on protected project data

## Objective

Reduce repeated GitHub write approvals and manual handoffs without broadening permissions or enabling an unverified autonomous trigger.

Deliver a concrete, tested, least-privilege operating procedure for one task -> one aggregated GitHub publication -> ChatGPT read-back verification.

## Authorized scope

1. Read GOVERNANCE.md, ARCHITECTURE.md, SECURITY.md, TASKS/TASK_TEMPLATE.md, REPORTS/REPORT_TEMPLATE.md, and P01-P05 reports.
2. Inspect the currently available Muse GitHub connector tools and documented input schemas. Do not infer undocumented behavior.
3. In the isolated private Muse workspace, prepare a batch-publication helper or precise runbook that accepts a bounded list of sanitized REPORTS/ and PATCHES/ files and publishes them using one supported multi-file write operation (e.g. push_files) in one commit.
4. Use synthetic, non-sensitive fixtures only. Dry-run the complete validation and batching logic locally. Include tests for: allowed path; denied path; duplicate path; empty batch; malformed content; secret/token-like content; database/binary artifacts; duplicate task/commit; failed preflight; write outcome UNKNOWN; and successful read-back verification.
5. Define deterministic manifest fields: task_id, source_task_commit, target_branch, files[], content_sha256, expected_parent, idempotency_key, publication_commit, readback_status, and final_state.
6. Define strict state transitions and fail-closed behavior. After an ambiguous/UNKNOWN write result, do not blindly retry; first read GitHub and reconcile whether the commit exists.
7. Document the exact human approval point and expected approval count. The target is one approval per task publication, not zero approvals.
8. Publish one sanitized P06 report to REPORTS/P06-BRIDGE-BATCHED-PUBLICATION-HARDENING.md using a single multi-file write operation if available. If unavailable, do not simulate or claim batching; report the actual limitation and use the smallest supported write count.
9. Read back the published report and record commit SHA, parent SHA, blob SHA, and evidence supporting the result.

## Explicit prohibitions

- Do NOT change GitHub or Muse permissions, connector grants, approval defaults, branch protection, repository visibility, or account settings.
- Do NOT click or select persistent Allow / Always Allow / Trust.
- Do NOT create, enable, or run polling, hooks, cron, schedules, webhooks, GitHub Actions, background processes, or automatic triggers.
- Do NOT create or modify credentials, tokens, secrets, cookies, or authentication state.
- Do NOT modify main or bridge/setup; do not merge.
- Do NOT access, modify, move, delete, or promote LUCA SYSTEM production data, Champion, historical records, databases, odds, ledger, or betting systems.
- No bookmaker access, scraping, betting, money movement, paid services, or external provider.
- No unapproved write outside the specified bridge branch and REPORTS/ or PATCHES/ paths.

## Acceptance criteria

- All source docs and prior reports are read and their constraints preserved.
- Batch capability is proven by actual supported connector schema and a dry-run; distinguish local dry-run from live GitHub write evidence.
- Synthetic tests are reported individually with pass/fail and reproducible commands.
- No secrets or real user/project data appear in fixtures or public output.
- One publication approval is achieved only if the supported multi-file write API genuinely supports it; otherwise state NOT_SUPPORTED / UNKNOWN precisely.
- Report read-back matches the intended content and the GitHub commit chain is recorded.
- Final verdict uses VERIFIED / PARTIAL / UNKNOWN / BLOCKED / NOT_RUN / FAILED.
- No permission expansion or automation activation occurs.

## Required report sections

1. Executive result and final verdict.
2. Sources inspected and exact tool/schema evidence.
3. Batch publication capability: VERIFIED / NOT_SUPPORTED / UNKNOWN.
4. Helper/runbook design and file hashes.
5. Synthetic test matrix with commands and results.
6. Approval count and exact human checkpoint.
7. Failure recovery and UNKNOWN-write reconciliation.
8. Security scan and data boundary.
9. GitHub publication commit, parent, blob, and read-back.
10. Explicit list of actions NOT performed.

## Stop conditions

Stop and report BLOCKED if any required permission, secret, paid service, protected-project access, settings change, trigger activation, or out-of-scope write would be necessary. Do not request expanded permissions automatically. Await Luca's explicit decision for any scope change.

Final target: one bounded, auditable publication per mission with one human approval, no persistent broad grants, no automation trigger, PAPER €0.
