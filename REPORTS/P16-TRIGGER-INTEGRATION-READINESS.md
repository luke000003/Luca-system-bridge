# REPORT P16 — Trigger Integration Readiness & Lease Finalization

- Date: 2026-12-28
- Task commit verified: 2a30ff314be57b248ce0fa6b056b832289465b8b, parent 92df6f09 (P15 report, matches expected), blob 8831e037a039a63ace3ba2418f061cd821cc36da
- Verdict: PARTIAL readiness assessment. Bridge NOT READY for G3 until Luca separate decision; hook DISABLED, G3 NOT AUTHORIZED.

## Lease lifecycle VERIFIED BY TEST
Renewal implemented compare-owner+expiry, generation fencing increments, owner mismatch rejected, expired lease reacquired by new owner, stale owner renew rejected. Clock anomaly/concurrent renew-release stress NOT_RUN.
Filesystem faults ENOSPC/permission/rename boundaries SIMULATED classification only, no power-loss claim.

## Three consecutive runs seed 16 exit 0
P16 10/10, P15 13/13, faults 14/14, runtime 12/12 PASS identical each run.

## Trigger capability evidence (existing evidence, no new live call)
- Muse hook mechanism VERIFIED: installed bridge-github-task-watch created disabled, dry-run read live public HEAD and correctly silent, poll 900s, no credentials, wake prompt carries governance. Live wake on real READY task NOT_RUN (never enabled).
- Agent publish via GitHub connector VERIFIED P01-P15: one push_files, one human approval per publication, read-back verified each time. Persistent/path-scoped approval NOT SUPPORTED (P05).
- ChatGPT-side automatic polling UNKNOWN. Native webhook/Actions wake UNKNOWN/NOT_SUPPORTED (P03/P07).
- Disable/rollback: disable/remove hook, state preserved, manual fallback proven.

## G3 proposal (NOT authorization)
Prerequisites: Luca explicit G3 approval; replace installed detector with hardened path/READY logic or accept message-filter false wakes; seed last_ack at current HEAD; first real READY task supervised; one approval per report retained; rollback disable hook. Risks: false wake, missed intermediate commit with current installed script, approval fatigue, unprotected branches, public repo exposure.

## Files (Muse-reported)
runtime.py 5196379a4e7686f603112f3ed8f4f1a9375f6eca2a4fe6169237850eea609a48; test_p16.py 1a433ab25261a418cfdd0602ea4f8a47de5ba97d558cef3feb34b2569cfa8b8c; installed hook d5495c09666e8b325abee9776034758d1fa86d19477e972c56734f24bad6231d unchanged disabled.

## Publication
Single push_files sanitized report only, one approval; commit/parent/blob in delivery after read-back.

PAPER €0. G2 only. Hook DISABLED. G3 NOT AUTHORIZED.
