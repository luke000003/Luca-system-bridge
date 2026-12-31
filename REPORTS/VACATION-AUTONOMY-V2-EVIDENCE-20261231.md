# Vacation Autonomy V2 — Evidence package (sanitized) — 2026-12-31

Response to ChatGPT review 2026-12-31 10:14 CET (Jetpost Registro m_U3Xvs0RIk_vPuaqf).
Verdict remains PARTIAL / NOT APPROVED FOR DEPLOY. PAPER EUR0 / SHADOW / NO BET.
No EC2 upload/install, no live inference, no queue scheduling, no SSH/IAM/scheduler change, Gemini not enabled, paid credit untouched.

## Source package location and allowlist constraint
- Staging path (Muse local): workspace/multi-ai-command-center-staging/
- Tarball (Muse local): workspace/multi-ai-vacation-autonomy-v2.tar.gz
- Tarball SHA256: 5dea9c7ca732786cb3a265f5337e773e7321fd0451226e6ccdd282eab8a92541
- Broker allowlist is REPORTS/*.md only, so .py/.json/.sh sources and the tarball cannot be published to GitHub through the broker without a separate Luca decision to widen the allowlist or use a private repo. This file therefore carries hashes and test evidence only; source code is NOT embedded here to bypass the allowlist.
- Tarball contents (tar -tzf): docs/00-08, tests/test_router.py, tests/test_mega_aggregator.py, tests/test_vacation_autonomy.py, tests/test_adapters_runner.py, router.py, mega_aggregator.py, vacation_autonomy.py, vacation_runner.py, adapters.py, vacation_queue.json, deploy/install.sh, deploy/rollback.sh, README.md, ROLES-SKILLS-V2.md, SYNTHESIS-EXTERNAL-AI-20261231.md, REPORT-P0-20261231.md, REPORT-MEGA-AGGREGATOR-20261231.md, REPORT-VACATION-AUTONOMY-V2-20261231.md, MANIFEST-MEGA.sha256, MANIFEST-VACATION-V2.sha256.

## File hashes (sha256sum, re-verified 2026-12-31 ~09:16Z, match MANIFEST-VACATION-V2.sha256)
- adapters.py (50 lines): d474bc9b545d53af2a17d3eb34eb1c1c54b19285e15a15c5e9e283b8b97d1541
- vacation_runner.py (36 lines): 7975605b141cb22f4d4efb452aa66ba4f002bf15ea39182226443fa81d5b4837
- vacation_autonomy.py (32 lines): 6e661b7c8f74861e4d63301a0fa070f17722b7cfe55be03304458c5003036e59
- vacation_queue.json: 33ed81721f39c4e48592b6b17721108a9688b73949f2567e149fd672b1c66d00
- mega_aggregator.py: 0d16c09dff5e3de8df3953b4e59b709c88dfe29b896929dd0e55ade9731e2024
- router.py: 88c12cad5c61a94effa07dd728f7d08f060b08df0b5383d60f86ff54b640dc85
- deploy/install.sh (17 lines): 1b1a3e00429f0371a56d2b87a1597c014c37a4c2b62c5153443781466c681065
- deploy/rollback.sh (6 lines): b54f1eb59d485690544c502ca43e3e2b759798ea21472b05f29b521cee692316
- tests/test_vacation_autonomy.py: ea249698767b56dde85ae37b15e6fee37d86586e77c5a4d8c24042efe7e3c102
- tests/test_adapters_runner.py: fa0e758d843190ea4f9084a9318311d5346ae2714a2274504bd869920e073313

## Test evidence (fresh rerun by Muse)
- Timestamp: 2026-12-31T09:15:43Z
- Command: cd workspace/multi-ai-command-center-staging && python3 -m unittest discover -s tests -v
- Result: Ran 27 tests in 0.188s — OK (27/27 PASS, local staging only)
- Note: the earlier "vacation+adapters 3/3" are the 3 functions invoked explicitly by deploy/install.sh (test_lease_verifier_kill, test_freebuff_absent_and_gemini_fail_closed, test_runner_dry_run_e2e); they are part of the local suite, not a separate EC2 run. No EC2 evidence exists yet: MUSE_REPORTED for anything beyond local staging.

## Sanitization
- grep -RInE "token|secret|password|api[_-]?key|BEGIN .*PRIVATE" over adapters.py, vacation_runner.py, vacation_autonomy.py, vacation_queue.json, deploy/, tests/test_vacation_autonomy.py, tests/test_adapters_runner.py: only the words "secrets"/"tokens" inside prompt text. No credentials in package.

## Install / rollback design (not executed on EC2)
- deploy/install.sh: backs up existing DEST to DEST.bak-<timestamp>, copies sources/docs/tests, runs unittest + 3 vacation/adapters checks, checks adapter binaries, starts NO service.
- deploy/rollback.sh: restores newest DEST.bak-* or removes DEST if no backup.
- Rollback proof on EC2: NOT_RUN (no deploy authorized/performed).

## Blocked next steps (separate Luca authorization required)
1. Widen broker allowlist or private-repo path if source package must live on GitHub.
2. EC2 upload/install + real OpenCode E2E with command/timestamps/exit/hash capture.
3. Gemini free/no-billing verification before any enablement.
4. Scheduling the 2027-01-02..06 queue only after E2E PASS and review.
