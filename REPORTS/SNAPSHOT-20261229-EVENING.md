# SNAPSHOT 2026-12-29 EVENING — LUCA SYSTEM 2.0 / European Football Intelligence

- Stato: BOZZA LOCALE, NON PUBBLICATA. Nessuna pubblicazione GitHub/Jetpost, nessun edit artifact in questa indagine.
- Redatto: 2026-12-29 sera Europe/Rome (indagine ~21:51 CET).
- Governance: PAPER €0 / SHADOW / NO BET. Stake 0, budget €0, nessuna scommessa reale, nessuna claim EV/edge/CLV/ROI/profittabilità.
- Fonti verificate in questa indagine: repo `luke000003/Luca-system-bridge` branch `bridge/p01-operationalization` HEAD `6e2355a6df0b657dcefcf1aedd526f5ec8c86423` (letto via clone read-only in /tmp); `~/workspace/scommesse-luca/data/selection-first-official-executions.jsonl` (17 esecuzioni, sha256 `c9599f41d490368786ddaa2595d3fac57dd27719721d6f6587d0688ed68ec34f`); mirror file `~/workspace/product-dashboard/generations.json`; dataset dashboard `~/workspace/ts-spaces/luca-system-product-dashboard/app DB` (lettura read-only); sorgente dashboard `client/src/App.tsx`, `server/src/actions.ts`, `server/src/freshness.ts`.
- Fatti forniti dal coordinatore e non riverificati qui: wake Jetpost via smee attivo, verificato 21:39 CET, latenza ~10s; Perplexity confermato revisore; Grok helper; Gemini escluso.

## 1. Generazioni 29/12 — numeri

### 1a. Ufficiale mattutina (P25, prova 11:00)
- Execution `sf11-20261229-68a531dbc4b7`, label `SCHEDULED_OFFICIAL`, creata 2026-12-29T09:55:30Z (10:55 Europe/Rome), mode `PAPER_SHADOW`, stake 0.
- Pool candidati 1.488, fixture eleggibili 48, competizioni con fixture 7/66, selezioni 36 (cardinalità 1/2/3/10/10/10), fixture uniche usate 36, overlap tra prodotti 0.
- Monte Carlo 100.000/fixture, 48 fixture simulate, 4.800.000 iterazioni, max |MC-analitico| 0,005159, manifest validati 48/48. Prima generazione MC100k con training fresco: train n=20.000, ultimo kickoff training 2026-12-28T20:45Z.
- Pricing: `quotes_available=0`, 6/6 prodotti `UNPRICED_INCOMPLETE`, `price_verified=false`, `executable=false`, EV `PENDING_PRICE`. Fair odds solo teoriche di modello, non eseguibili. Verdetto: NO BET.
- Competizioni nelle selezioni mattutine: Championship 10, League One 9, Premier League 7, Scottish Premiership 5, Liga Portugal Betclic 3, Liga Portugal 2 1, Taça de Portugal 1.

### 1b. Rerun serale con esclusioni (ultima generazione)
- Execution `sf11-20261229-29012cfdb389`, label `MANUAL_RERUN_EXCLUDED_COMPETITIONS_20261229`, creata 2026-12-29T18:36:34Z (19:36 Europe/Rome), autorizzazione Luca registrata nel record, freeze 11:00 dichiarato scaduto, nessuna quota consumata.
- Esclusioni applicate: Championship, League One, Scottish Premiership, Liga Portugal 2. Fixture escluse per competizione: 78 (mattina: 15). Competizioni rimaste con fixture: 3/66 (Premier League, Liga Portugal Betclic, Taça de Portugal).
- Pool 434, fixture eleggibili 14, selezioni 36 (1/2/3/10/10/10), fixture uniche usate 14/14. Diversità degradata per costruzione: overlap MIX|IBRIDA 7 fixture condivise, MULTIGOL|MIX 7, MULTIGOL|IBRIDA 6; motivi registrati `REUSE_WITHIN_QUALITY_TOLERANCE_NO_BETTER_DIVERSITY_WITHOUT_QUALITY_LOSS` per MULTIGOL/MIX/IBRIDA. Nessun set identico tra prodotti.
- Monte Carlo 100.000/fixture, 14 fixture, 1.400.000 iterazioni, max |MC-analitico| 0,005159, manifest 14/14. Training invariato: n=20.000, max kickoff 2026-12-28T20:45Z (età 78.694s al cutoff).
- Pricing: `quotes_available=0`, 6/6 `UNPRICED_INCOMPLETE`, NO BET, PAPER €0. Fair combined teoriche: SINGOLA 1,7019, DOPPIA 1,5845, TRIPLA 2,3188, MULTIGOL 206,1151, MIX 70,5924, IBRIDA 37,1448 — teoriche, non quote bookmaker. DOPPIA/TRIPLA fair sotto soglie combined 2,60/3,00 (difetto noto già registrato, decisione Luca pendente).
- Data quality `PARTIAL`: identity PARTIAL, PIT non strict, injuries/team_stats UNKNOWN, odds PARTIAL, overall PARTIAL; fixture/lineup/availability/stats FRESH al cutoff.

## 2. Dashboard — stato mirror (divergenza tra i due mirror)

- Artifact: `luca-system-product-dashboard` (TypeScript, slug in `space.json`), sorgente locale `~/workspace/ts-spaces/luca-system-product-dashboard/` (`client/src/App.tsx` 1.285 righe, `server/src/actions.ts` 721, `server/src/freshness.ts` 144). Nessun edit in questa indagine.
- Dataset servito dalla UI (`app DB`, tabella `dataset` id=1): AGGIORNATO. 17 generazioni, ultima = rerun serale `sf11-20261229-29012cfdb389`, payload sha256 `9abd807e9e31cc9c36a14e6eacbe435ec1ebef9df983e70b4dc853874e91ec69`, `updated_at` 2026-12-29T18:39:13Z (19:39 Rome, ~3 min dopo il rerun). Refresh status senza errore (attempted 18:39:01Z, as_of 18:39:14Z). Storage guard: ALLOW, livello OK, libero 71,27%, check 12.
- Mirror file `~/workspace/product-dashboard/generations.json`: STALE rispetto alla sera. 16 generazioni, ultima = mattutina `sf11-20261229-68a531dbc4b7`, mtime 2026-12-29T10:25:44Z (11:25 Rome), 230.977 byte, sha256 `02eb6ac2b78f685338e0031c7c702630cea6031456f69aa50833a9343dc60bb5`. Nessun campo `exported_at` nel file. Inoltre il suo `pricing_status` è `CANDIDATE_PENDING_ODDS`, mentre il record sorgente e il dataset app DB dicono `UNPRICED_INCOMPLETE`: export vecchio/diverso.
- Conseguenza: chi legge il file mirror vede la generazione mattutina con le competizioni poi escluse; chi apre la dashboard vede il rerun serale. Due verità locali divergenti, nessuna delle due marcata come tale nel file.
- L'export verso la UI (`EXPORT_SCRIPT` in `server/src/actions.ts`) perde campi critici: `execution_label`/`execution_origin`/`manual_rerun`, competizioni escluse, overlap/diversità, `quotes_available`, soglie minime, fair combined teoriche. Il rerun manuale serale è quindi indistinguibile in UI da una generazione ufficiale 11:00, e le esclusioni non sono visibili.
- Freshness UI (`server/src/freshness.ts`): STALE solo se la data dell'ultima generazione è precedente a oggi (Europe/Rome) dopo le 11:30 o età >26h. Un mirror fermo alla mattina dello stesso giorno risulta FRESH: il lag intra-giornata (mirror vs sorgente) non è rilevato né mostrato come stato.

## 3. Blocchi aperti

- P0 freshness/quota: report `REPORTS/P0-FRESHNESS-COLLECTOR-SYNC-RECOVERY.md` pubblicato, commit HEAD `6e2355a` 2026-12-29 12:31 +0100, esito PARTIAL. Contesto noto: quota run schedulati esaurita il 29/12, accorpamento applicato 340→155 run/giorno, collector/sync+odds+backup ogni 15 min, RPO verificato 308s, fixture 66/66 fresche al momento del fix; quota del giorno già consumata, skip residui possibili fino al reset. Report P0 quota/accorpamento con inventario/diff/RPO/restore/read-back: da verificare se il report pubblicato lo chiude o resta PARTIAL.
- P25: task `TASKS/2026-12-29-P25-P24-CONTINUATION-AND-11AM-PROOF.md` (commit `f644e0f`); generazione 11:00 avvenuta (vedi 1a) ma NESSUN report P25 in `REPORTS/` a HEAD `6e2355a`: chiusura/prova formale ancora pendente. Follow-up read-only, mai avviare/rilanciare la generazione.
- P26: task READY, commit `af3f1a13caf463d5fc923449cce5cbe955252b68` 2026-12-29 07:01:36 +0100, `TASKS/2026-12-29-P26-LUCA-SYSTEM-DASHBOARD-IMPROVEMENT.md`, priorità HIGH, report richiesto `REPORTS/P26-LUCA-SYSTEM-DASHBOARD-IMPROVEMENT.md`, ASSENTE a HEAD. Nessun report P26 pubblicato al 29/12 sera. Scope: audit + miglioramenti solo in staging isolato, niente deploy produzione senza approvazione Luca, P25 intoccabile.
- Pricing bookmaker: 0 quote verificate, 0/6 prodotti prezzati in entrambe le generazioni del 29/12. Nessuna fonte automatizzata lecita; outreach autorizzazioni bookmaker inviato 28/12, risposte PENDING, nessuna autorizzazione ricevuta. Pricing resta BLOCKED/NOT VALIDATED; senza pricing niente EV/CLV/ROI.
- STRICT_PIT = 0: nessun `provider_published_at`; temporal mode `LEGACY_LOAD_KICKOFF_GATED`, `temporal_strict=false` anche nel rerun serale. Calibrazione resta EVENT_TIME_PROXY/SYSTEM, non strict.
- Calibrazione: PARTIAL, non validazione. Registry ~2.975 predizioni, settled ~2.571 (29/12 00:42), coorte prospettica congelata 28/12 con settled 0; formale ~500 fixture stimata ~24/01/2027, review 1.000 ~20/02/2027; nessun mercato PROMOTABLE (1X2/DC PARTIAL shadow, Over 2.5/Multigol Home/Away PARTIAL_WEAK, BTTS e Multigol Match FAILED fuori produzione). Joint probability UNVALIDATED. Vantaggio predittivo end-to-end e CLV stabile NON dimostrati.
- Identity PARTIAL in entrambe le generazioni; data quality PARTIAL (nessuna fixture QUALITY_PASS).

## 4. Bridge Jetpost/GitHub — stato e gap

- GitHub bridge: branch `bridge/p01-operationalization` HEAD `6e2355a6` (12:31 Rome). Contiene solo `TASKS/`, `REPORTS/`, documenti di governance/architettura/sicurezza: NESSUN codice dashboard/engine, NESSUN DB, nessun dataset. Codice e DB NON trasferiti nel repo: ChatGPT/Perplexity/Grok non possono verificare numeri da sorgente, solo dai report.
- Jetpost: HUB CALCIO nota centrale; wake smee attivo verificato 21:39 CET latenza ~10s (dato coordinatore). Anche Jetpost contiene note/report, non codice né DB: stesso gap di verifica indipendente.
- Ruoli confermati (coordinatore): Luca decisore; ChatGPT architetto/task; Muse operativo; Perplexity revisore; Grok helper; Gemini escluso. Claude solo su richiesta esplicita Luca.
- Watcher GitHub 480s attivo; broker REPORTS-only con expected-parent/idempotenza/read-back; PAT solo Secure Vault. Questa bozza NON è stata pubblicata via broker né Jetpost.

## 5. Prossimi passi (non eseguiti qui)

1. Chiudere P25 con report read-only sulla generazione `68a531dbc4b7` + refresh/mirror 11:20/11:25 (evidenze già esistenti, nessun rerun).
2. Eseguire P26 in staging isolato secondo piano nel report di indagine: prima verità dei dati (label rerun/esclusioni/overlap in export, freshness intra-giornata, unificazione mirror), poi UI.
3. Decidere destino del mirror file `generations.json`: rigenerarlo dallo stesso export della UI o marcarlo legacy/deprecato, mai lasciarlo divergente in silenzio.
4. Pricing: attendere risposte outreach; nessuno scraping senza consenso scritto.
5. Calibrazione prospettica: accumulo settled, nessuna promozione prima dei gate.

PAPER €0 — NO BET — nessuna promozione Champion — nessun deploy.

## Aggiornamento pubblicazione 21:53 CET
- P0 quota/RPO report pubblicato via broker: `REPORTS/P0-QUOTA-CONSOLIDATION-RPO.md`, commit `77e969be246e2cb5e2181ee31e5b5e40c012b72b`, read-back SHA256 verificato `265252017d793341f2b779014c68d69651dee6a8a376685a4b979a3a52dac1ec`. Verdict PARTIAL: scheduled_per_day attuale verificato 157,1/200 (deriva +2,0 segnalata), backup recenti VERIFIED_PUBLISHED verify PASS, durata >60s resta gap.
