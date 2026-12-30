# P26 + P28-P32 + P0 backup — distribuzione Claude confermata da Luca 30/12/2026
Verdict PARTIAL. PAPER EUR0 / SHADOW / NO BET. Watcher 480s non modificato, nessuna modifica produzione/scheduler.

## P26 dashboard diff/test (read-only, 30/12/2026)
- Mirror generations.json: 18 generazioni, SHA256 51c0a1c98c21fd2fe97176bcca3f05c19a87c26bdd697f1aae743f0e492f81fd, ultima sf11-20261230-e9716c727351 creata 2026-12-30T09:55:19Z, pool 310, MC 100000/fixture, 10 fixture simulate, max|MC-analytic| 0.005045.
- Cardinalita esatta 1/2/3/10/10/10, pricing CANDIDATE_PENDING_ODDS 6/6, combined null, bookmaker null: coerente UNPRICED/NO BET, 0 prezzi verificati.
- Overlap selezioni ultima generazione: MULTIGOL|MIX 5/10, MULTIGOL|IBRIDA 4/10, MIX|IBRIDA 4/10, DOPPIA|MIX 2, DOPPIA|IBRIDA 2, TRIPLA|IBRIDA 2. Pool piccolo (10 fixture eleggibili): overlap dichiarato, non risolto.
- Diff vs P26 29/12: mirror 17->18 generazioni con generazione 30/12 presente; pricing_status mirror ancora CANDIDATE_PENDING_ODDS (UI mostra UNPRICED_INCOMPLETE); execution_origin assente nel mirror (label inferita). Resta PARTIAL: auto-update pagina aperta non provato in produzione.

## P28-P32 coordinator prova reale senza modificare watcher
- Watcher script SHA256 prima/dopo identico: deb73b877d0198b13252691ab5ec20fc19cfe330f1d481e2b2efaca499170705.
- Test offline: parser 10/10 PASS (valid/markdown/empty/truncated/incomplete/429/500/cost), coordinator duplicate/kill-switch/daily-cap PASS.
- Prova reale oggi: coordinator.jsonl REVIEWED su df3b058c e dc5251d2 (HEAD ruoli), modello liquid/lfm-3-1.7b:free, cost_usd 0; PARSE_FAILED fail-closed su 133e99b9 cost 0, nessuna promozione stato.
- Ripetizione su dc5251d2: DUPLICATE_SKIPPED, nessuna chiamata, nessun costo.
- Limite: review AI_OBSERVATION non verificata, non autorita su probabilita/selezioni.

## P0 backup oltre 60s (read-only)
- Ultimi 20 backup: mediana 356.8s, range 232.1-437.8s, target <60s FAILED architetturale.
- Causa: copia completa ledger DB (backup dir 4.9G) via SQLite Online Backup + raw pool content-addressed + verifica hash-chain/payload/raw a ogni run; nessun incrementale certificato su ledger reale.
- Integrita OK: ultimo backup odds-backup-94c63aadb60531994818e8c1 359.1s, verify PASS 17.6s, manifest 02b85f0a65c359710a1bdfd0810f95193d37373b81b15f1622c64ee3e5a3d202, RPO entro 1200s.
- Fix richiede decisione Luca: incrementale certificato o target rivisto; nessuna modifica applicata.
