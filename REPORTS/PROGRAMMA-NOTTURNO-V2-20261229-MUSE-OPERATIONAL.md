# PROGRAMMA NOTTURNO V2.0 — Muse operational stream — 2026-12-29 22:25 CET

Status: PARTIAL. PAPER EUR0 / SHADOW / NO BET. No spend, no real bets, no credentials used beyond registered connectors, history/Champion untouched.

Governance (per Luca confirmation relayed by parent): Perplexity chief coordinator, Muse operational.

## Measured checks (2026-12-29 ~21:22-21:26 UTC)

1. Freshness/RPO recovery: phase12-freshness-status.json generated 21:22:20Z, overall PARTIAL; fixture FRESH 66/66 (age 49s); stats/lineups/incidents/player_stats/availability PARTIAL 35/66 hash-only; team_stats UNKNOWN; odds PARTIAL (run state only, age 883s, not price freshness); training STALE by european-engine-db mtime note (train_max_kickoff in registry 2026-12-28T20:45Z). Backup evidence latest VERIFIED_PUBLISHED 21:17:05Z (odds-ledger-backup-15m, 3.202s) => RPO ~9-11 min at check, within 20 min target. Disk 30% used, 104G free; storage guard ALLOW/OK free_pct 71.44.
2. Pricing lawful: 0. Latest execution sf11-20261229-29012cfdb389 (MANUAL_RERUN_EXCLUDED_COMPETITIONS_20261229, 18:36Z): 6/6 products CANDIDATE_PENDING_ODDS / UNPRICED_INCOMPLETE, NO_EXACT_CURRENT_CONFIRMED_PRICE on all legs checked, combined_odds null. NO BET stands.
3. STRICT_PIT: 0. Freshness contract: strict_pit=0, provider_publication=0/67540, proxy != STRICT. Registry pit_status: PIT_COMPLETE 959, none 2163 (forward system only).
4. Calibration accumulation: prospective-shadow-registry.jsonl 3,122 records / 445 fixtures, kickoff 2026-12-19 to 2027-01-01, settlement_status all PENDING in registry file (settlement is derived elsewhere; not re-derived this stream). Markets ~445-447 each across 7 families. No promotion claim.
5. Exclusions: excluded_competitions.json verified: League Two 87, National League 91, CAF Champions League, Championship 12, League One 86, Scottish Premiership 13, Liga Portugal 2 88 (last four since 2026-12-29). Registry still holds 1,039 historical records from excluded competitions (Championship 330, League One 317, Scottish Premiership 126, Liga Portugal 2 112, League Two 77, National League 77), prediction timestamps up to 2026-12-29T17:48Z (pre-exclusion rerun). History preserved, not deleted; future generations must exclude. Flag for coordinator: decide whether calibration cohorts should be reported with/without excluded competitions — no silent rewrite.
6. Dashboard proof: FIXED this stream (reversible, gated). Mirror was stale: 16/17, missing sf11-20261229-29012cfdb389. Ran mirror_exporter.py --check (CHECK_MISSING_ENTRIES), then exporter: APPENDED 1, backup generations.json.bak sha256 02eb6ac2..., canonical sha256 unchanged c9599f41..., entry_hashes_verified 17, latest_consistent true. Re-check: CHECK_OK 17/17.

## Not done / limits
- No new generation, no retraining, no pricing outreach, no STRICT_PIT provider fix (blocked: no provider_published_at), no calibration settlement re-derivation, no Champion change.
- Training freshness signal conflict (STALE mtime note vs registry train_max 28/12) left as PARTIAL, not resolved this stream.

Next measurable steps: 11:00 generation with exclusions enforced + dashboard mirror check same cycle; calibration settled count growth; lawful pricing only via written bookmaker authorization/feed.
