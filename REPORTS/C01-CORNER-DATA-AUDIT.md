# C01 — CORNER INTELLIGENCE DATA AUDIT & DISCOVERY
Date: 2026-12-29 Europe/Rome. READ-ONLY / PAPER €0 / SHADOW / NO BET. Corners remain a BLOCKED market in current products; this audit does not authorize unblocking.

## 1 Executive summary — PARTIAL
Corner data EXISTS and is usable for a shadow research model in 6 leagues, but NOT for the 66-competition perimeter, NOT with half/interval/timeline granularity, and NOT with verified PIT timestamps. Independent corner Monte Carlo: technically feasible in shadow for covered leagues only; production feasibility NOT_VERIFIED.

## 2 Source inventory — VERIFIED
Only existing infrastructure examined, no new provider/account/spend.
- football-data.co.uk: PRESENT, source_id=1 in external-sources database, label STORICO, weekly download, internal use.
- football-data.org: PRESENT, source_id=2, free tier PROVVISORIO (fixtures SA 2026/2027, 0 corner rows).
- BSD (primary): corner markets total_corners/corners_1x2 accepted in bsd_adapter as odds markets only; no corner stats columns in european-engine database (46 tables, 0 corner columns) or phase12-freshness database (detail payload hash only, no queryable corner fields).
- SportScore/OpenFootball/OpenMatchday/TheSportsDB/Highlightly/ESPN/StatsBomb OD/soccerdata: NOT PRESENT as corner data sources in workspace databases (UNKNOWN beyond name mentions; no corner tables).
- Other 7 databases checked (ledger, historical-pilot, manual quotes, research candidates, scouting shadow, serie-c shadow, european-engine): 0 corner columns VERIFIED.

## 3 Real coverage — VERIFIED
external-sources match_stats(corners_h,corners_a): 7,271 rows, 7,270 with both corners non-null.
Competitions/seasons: D1, E0, F1, I1, I2, SP1 each 2023/2024, 2024/2025, 2025/2026 full + 2026/2027 partial to 2026-12-14. Coverage near 100% (only D1 2024/2025 305/306). SA 380 fixtures, 0 corners.
Teams: 175 distinct home/away, matches per team 13-131.
NOT available: first/second half corners, 15-min intervals, corner timeline. Conceded, recent form, venue splits derivable from home/away corners.
Perimeter gap: 6/66 competitions covered = 9.1% of LUCA SYSTEM perimeter.

## 4 Quality/anomalies — VERIFIED
Null corners: 1/7,271. Negative or over 30 per team: 0. Duplicate fixture in match_stats: 0. Max home 26, away 18, total 28, min total 0.
Mapping: external-sources teams (175) are a separate identity space; fixture_link=0, crosswalk=0 — NO verified mapping to european-engine team IDs (4,512 teams). Main integration blocker.
Leakage/PIT: acquired_at present but bulk historical import 2026-12-18; no provider published timestamp, STRICT_PIT=0. Historical rows = EVENT_TIME_PROXY only.
Labels: STORICO 6,546, PROVVISORIO 725.

## 5 Statistics — VERIFIED (n=7,270)
Home corners mean 5.331 median 5 sd 2.955 var 8.733. Away mean 4.317 median 4 sd 2.588 var 6.697. Total mean 9.648 median 9 sd 3.387 var 11.470.
Correlation home-away corners: -0.259. Variance/mean total 1.19, mild overdispersion vs Poisson.
Half/interval distribution: NOT_RUN, data absent.

## 6 Gaps — VERIFIED
No half/interval/timeline; no 60/66 competitions; no team crosswalk; no PIT timestamps; no validated corner pricing; no lineup/player corner drivers.

## 7 Architecture — VERIFIED
external_sources module owns ingest (fixtures 7,651, results 7,421, match_stats 7,271, odds snapshots 405,308). No corner module in selection/Monte Carlo path; Champion/Baseline untouched. Integration point: new isolated shadow module, read-only.

## 8 Feasibility — PARTIAL
Shadow corner model feasible on 7,270 matches / 6 leagues for research. NOT feasible today: 66-competition coverage, half markets, PIT-clean prospective validation, pricing/EV, product inclusion (market BLOCKED).

## 9 Recommendation
Keep corners BLOCKED in products. If Luca authorizes shadow phase: team crosswalk with verification sample, PIT rules declared, walk-forward calibration 2023-2026, prospective shadow registry before any promotion discussion. No new provider without separate authorization.

## 10 Next-phase tests — NOT_RUN
Crosswalk accuracy, walk-forward vs baselines, calibration by league/season, correlation structure, prospective registry 500+ fixtures, pricing legality.

Verdict: PARTIAL. PAPER €0, NO BET, no modification to database/production/Champion/ledger.
