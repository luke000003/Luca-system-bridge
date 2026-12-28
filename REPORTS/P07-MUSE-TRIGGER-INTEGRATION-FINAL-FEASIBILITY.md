# REPORT P07 — Muse Trigger Integration: Final Feasibility

- Date: 2026-12-28
- Task commit verified: 11f4f6493001215fb5f8df1a1ee1fe4a3ff65e6c, parent 2e607ad2 (P06 report), blob 687e315fed8cb17872221280b766e6abb964bdcc

## 1. Executive verdict
PARTIAL. Shortest safe path exists and is prepared disabled: Muse hook polling the public bridge branch (no credentials) waking the agent, P06 batched publication with one approval. Activation requires one explicit Luca decision; nothing is technically blocked on the Muse side. ChatGPT-side automatic polling remains UNKNOWN.

## 2. Prior evidence reconciliation
P03 trigger audit, P04 disabled hook, P05 approval audit, P06 batched publication: commit chain verified through 2e607ad2, constraints preserved, no contradictions found. Muse-reported synthetic tests were rerun in P07 (below), upgrading them from reported to rerun evidence.

## 3. Files and recomputed hashes (rerun in P07)
- bridge_hook.py 0a052f04e3b734773d297e58da40185131daeeb7cfe14a117bed1389b221dfa4 (unchanged)
- test_bridge_hook.py 2d8348cbf4d9adc603dfa9d0671a0a2e1797fc57f36eedf4f024c4494a622b46 (unchanged)
- batch_publish.py 188863b13872b232c63eaf3b96a58b747895d9bc75991b565eb55d915bb72b2a (unchanged)
- test_batch_publish.py de496daafb9c150f7082aff7c98f98ccd730f9c0b7e5ba1e76b9405d23b3caf1 (unchanged)

## 4. Trigger matrix
| Path | Class | Permissions/secrets | Cost | Reliability | Revocable |
|---|---|---|---|---|---|
| Muse hook polling public branch | VERIFIED mechanism (docs + registry + dry-run design), live bridge hook NOT_RUN | none (public, no connector credentials in hooks) | €0 | polling latency minutes, dedupe/idempotency designed | disable/remove hook |
| Muse scheduled task polling | VERIFIED mechanism | connector read; write still approval | €0 | heavier per check | disable/delete schedule |
| Native GitHub webhook to Muse | UNKNOWN, no documented receiver | would need endpoint+signature | unknown | unknown | unknown |
| GitHub Actions to Muse | NOT_SUPPORTED as wake path (no documented route) | secrets risk | free minutes | n/a | n/a |
| Connector notifications | UNKNOWN, connector observed pull-based | n/a | €0 | n/a | n/a |

## 5. Security analysis
Least privilege: public read-only poll, no secrets, governance validation of untrusted task content, allowlist REPORTS/PATCHES, one approval per publication, no persistent Allow, branches reported protected=false so approval remains the control. Risks: prompt injection via public tasks (fail-closed BLOCKED), duplicate wake (idempotency+lease), stale tasks (READY+base check), UNKNOWN write (read-back reconcile, P06).

## 6. Registry inspection (read-only)
2 hooks exist, neither bridge-related, unchanged since P04 (one disabled backup-stability, one enabled hourly maintenance hash). No bridge trigger, no registry change in P07.

## 7. Recommended architecture + activation gates
Hook poll 15 min public HEAD -> wake on new READY task -> validate governance -> execute authorized scope -> P06 batched report, one approval -> ChatGPT read-back. Gates: G1 Luca authorizes hook creation disabled; G2 dry-run on live public HEAD; G3 Luca enables; G4 first real task test with Luca watching; rollback = disable/remove hook, state preserved. Lease/timeout, duplicate suppression, stale handling, UNKNOWN recovery, audit log (hook log + report commits) as designed P04/P06.

## 8. Disabled draft tests rerun in P07
Hook synthetic 10/10 PASS, batch synthetic 13/13 PASS (commands python3 test_bridge_hook.py / test_batch_publish.py). Dry-run only, no network/subprocess/credentials/writes in drafts, ENABLED=False hardcoded.

## 9. Manual fallback
Luca says "esegui Pxx su GitHub" (as today): Muse pulls task, executes, publishes batched report with one approval, ChatGPT verifies. Zero cost, proven P02-P07.

## 10. Publication
Single push_files operation; commit/parent/blob in delivery to Luca after read-back.

## 11. NOT performed
No hook/cron/polling/webhook/Actions/trigger activation or registry edit, no permission/settings/branch-protection change, no persistent Allow, no credentials, no main/bridge/setup edit, no merge, no production/Champion/ledger access, no bookmaker/money/paid services.

Final verdict: PARTIAL — prepared and verified disabled; activation is a separate explicit Luca decision, not a technical block.
PAPER €0.
