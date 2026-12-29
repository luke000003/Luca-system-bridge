# P0 — Freshness Collector/Sync Recovery — 29/12/2026

Verdict: **PARTIAL** — raccolta ripristinata e verificata in 2 cicli reali; quota giornaliera residua ancora sopra limite per job fuori scope collector/sync.
Governance: PAPER €0 / SHADOW / NO BET. Watcher 480s intatto. Nessun costo/provider/credenziale.

## Diagnosi causa radice (VERIFIED)
- Limite run schedulati: 200/giorno, runs_left_now=0, scheduled_per_day prima 820.1, skipped_last_day 36, primo skip 29/12 10:58:51 CET, ultimo 12:28:51 CET.
- phase12-freshness-sync-5m: 5m = 288/giorno; bsd-odds-capture-t90-t15: 5m = 288/giorno; odds-ledger-backup-15m 96/giorno; 5 job orari 24/giorno ciascuno; job 6h/daily residui.
- Run history entrambi collector/sync: ultimi 10 tutti "Skipped due to the daily limit on scheduled runs", started_at null. Non guasto BSD/script: quota scheduler esaurita.
- Freshness file prima: generated_at_utc 2026-12-29T09:54:23Z (10:54 CET), fixture timestamp 09:53:53Z, 66/66 allora; età ~5.660s alla diagnosi. Dato obsoleto, non prova freschezza attuale.
- Collector odds ultimo cutoff backup 11:00:02Z; backup RPO status 1.876s >1.200s target al controllo (cutoff vecchio per collector fermo).

## Correzione minima applicata (reversibile)
- Config originali salvate hidden_files/P0-FRESHNESS-20261229/, SHA256 phase12 0ef721908f7389ed44f7e072b31b16bf336cb45e1243ac14c3e3fb86996c7d3a, odds ee8684230ef678962c381d162a2fa6fa4760c614df4a6ccea5ef6aa84b57e29f.
- phase12-freshness-sync-5m: interval 5m -> 15m, body consolidato esegue in sequenza data_freshness_phase12.py poi odds_capture.py --max-events 40, timeout 900s effettivo.
- bsd-odds-capture-t90-t15: enabled true -> false (funzione assorbita, definizione preservata).
- scheduled_per_day: 820.1 -> 628.1 -> 340.1. Risparmio 480 run/giorno.
- Rollback: cron.update phase12 interval 5m + body originale salvato; cron.update bsd-odds enabled true. Nessuna cancellazione.
- Tradeoff dichiarato: cadenza 15m supera stale_after 600s del contratto freshness; generazione preflight può trovare fixture >600s tra cicli. È conseguenza matematica quota 200: due job 5m da soli =576/giorno.

## Due cicli consecutivi verificati (runtime reale, manuale post-diagnosi)
- Ciclo1: run p12-20261229T112936, started 11:29:36Z finished 11:30:17Z, 40.2s, VERIFIED, fixture ok 66/66 failed0, requests66, HTTP401/429 0, details ok125/125, generated 11:30:17Z, fixture source timestamp 11:29:36Z age41s.
- Ciclo2: run p12-20261229T113025, generated 11:31:04Z, 39.2s, competitions_fresh 66/66, fixture source 11:30:25Z. Odds capture successivo exit0, acquisitions_recorded 9, queue_remaining 0.
- Overall PARTIAL resta: detail domains 35/66, team_stats UNKNOWN, training domain stale nel file, strict_pit 0. Fixture freshness FRESH, non dichiarare tutto FRESH.

## Residuo P0 fuori scope autorizzato
- scheduled_per_day 340.1 > limite 200: backup 96, job orari (retention/challenger/reliability/shadow/referral-check) 120, 6h/daily ~28, collector consolidato 96.
- Senza ridurre/consolidare anche backup/orari/referral (non autorizzato in questa missione: solo collector/sync), skip torneranno quando quota giornaliera si esaurisce, prevedibilmente nel pomeriggio.
- Proposta prossima decisione Luca: backup 15m->60m (96->24), orari shadow/challenger/referral ->6h, retention/reliability restano orari; target totale <200 con collector 15m.
- Backup/RPO: ultimo VERIFIED_PUBLISHED odds-backup-aa77158c62f3f4f0dedd7385, cutoff 11:00:02Z, RPO 1.876s fuori target finché prossimo backup con cutoff nuovo non pubblica; quota esaurita oggi può saltarlo.
- Training/mirror: generazione 11:00 completata MC100k training fresco; mirror exporter 11:25 schedulato, nessun impatto dalla correzione collector.
- Nessun componente protetto modificato: Champion/ledger/DB originale/modelli/watcher intatti; scritture solo store phase12/odds capture previsti dai job e definizioni cron collector/sync.
