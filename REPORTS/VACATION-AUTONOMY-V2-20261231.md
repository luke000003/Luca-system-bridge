# Vacation Autonomy V2 — 2026-12-31

Verdict: PARTIAL. PAPER EUR0. No spend/PAYG. No production/DB/ledger.
Freebuff excluded from autonomous routing (ToS human-use).
Gemini adapter fail-closed until free/no-billing project verified; paid credit untouched.

Implemented:
- adapters.py: OpenCode free primary, Codex read-only ChatGPT-login, Kilo Auto Free, Gemini gated; allowlisted argv, no shell, scrubbed env, timeout, 429 stop.
- vacation_runner.py: serial one mission, lease, kill switch STOP_ALL, evidence SHA256 verifier.
- vacation_queue.json: 5 missions 2027-01-02..06, read-only/shadow, reviewers assigned.
- deploy/install.sh: backup, copy, 27 unittest + vacation/adapters 3/3, adapter binary check, no service started.

Verified locally:
- unittest 27/27 PASS
- vacation+adapters 3/3 PASS
- dry-run E2E DONE verified (state cleaned after, queue not consumed)

Blocked / next on EC2 via parent browser Instance Connect:
1. Upload tarball, verify SHA256, run deploy/install.sh.
2. Innocuous real E2E one mission (OpenCode), capture command/timestamps/output/exit/hash.
3. Verify Gemini free/no-billing in AI Studio before GEMINI_FREE_VERIFIED=1; otherwise Gemini missions fallback/block.
4. Schedule runner daily 2027-01-02..06 only after E2E PASS; no second watcher.
5. Publish evidence GitHub REPORTS + Jetpost Registro, read-back.

Tarball SHA256: 5dea9c7ca732786cb3a265f5337e773e7321fd0451226e6ccdd282eab8a92541
Report SHA256: f20b30fd63a4a882e4d84171cae456e5a47af171f78f7b325d6ed3f1b9c0f60c
