# P0 — Quota run schedulati, consolidamento cron e RPO backup (29/12/2026)

**Verdict: PARTIAL**
**Governance: PAPER €0 — nessuna scommessa reale, nessuna spesa, nessun provider a pagamento.**
**Stato pubblicazione: BOZZA locale, NON pubblicata via broker (evitare race; pubblicazione a cura del coordinatore).**

## 1. Problema

Il 29/12/2026 la quota giornaliera dei run schedulati (limite **200 run/giorno**) è stata esaurita dal carico pianificato pre-consolidamento (**340,1 run/giorno** riportati; il file di rollback arrotonda a «342»). Conseguenza: run saltati, inclusi collector/backup, con degrado di freshness e RPO (RPO ~40 minuti e freshness ~90 minuti stale nella fase critica, valori riportati nel contesto P0).

Evidenza quota residua del giorno, verificata in sola lettura il 29/12/2026 ~21:51 CET via `cron.list`:

- `limit_per_day`: 200
- `runs_left_now`: **4**
- `skipped_last_day`: **36**
- primo run saltato: 29/12/2026 10:58:51 CET; ultimo run saltato: 29/12/2026 12:28:51 CET

La quota del 29/12 era quindi già consumata prima/durante il consolidamento: il beneficio pieno si misura dal reset del giorno successivo. Residui skip possibili fino al reset.

## 2. Decisione e intervento

Consolidamento approvato da Luca il 29/12/2026 (rollback registra approvazione 12:58 CET) e applicato lo stesso giorno:

- **Prima:** 340,1 run/giorno pianificati (quota 200) — valore riportato nel contesto P0.
- **Dopo (a consolidamento appena applicato):** **155,1 run/giorno** — valore riportato; risparmio aritmetico 185,0 run/giorno, coerente con la somma delle frequenze dei job disabilitati (vedi §3).
- **Stato attuale verificato** il 29/12/2026 ~21:51 CET via `cron.list`: `scheduled_per_day` **157,1**, `available_per_day` **42,9** sotto la quota 200. Il +2,0 rispetto ai 155,1 post-consolidamento è una variazione successiva/non attribuita in questa bozza (nessuna causa inventata); resta comunque sotto quota con margine 42,9 run/giorno.
- Job accorpati: **disabilitati, non rimossi** → rollback esatto possibile.
- Watcher bridge (480s) intatto; EA FC / Instagram / referral intatti; PAPER €0 invariato.

## 3. Inventario before/after e diff

Fonte: `~/workspace/goals/betting-record-and-calibration-system/hidden_files/CRON-CONSOLIDATION-20261229/ROLLBACK.md` + `originals/` (14 definizioni originali) + verifica read-only `cron.list`/`cron.status`/`cron.view` del 29/12/2026 ~21:51 CET.

Integrità originali: `sha256sum -c originals.sha256` → **14/14 OK** (verificato in questa sessione).

### Host consolidati (attivi, verificati)

| Host | Cadenza | Step sequenziali | Ultimo run verificato |
|---|---|---|---|
| `phase12-freshness-sync-5m` | 15m (96/giorno) | collector/sync phase12 → odds capture → backup finale (verify a ogni run, restore-drill 1/ora, status) | run 21:36 CET succeeded; run 21:51 CET in corso al momento della verifica; next 22:06 CET |
| `backup-retention-daily` | 1h (24/giorno) | shadow-logger → challenger → retention → reliability | 21:27 CET succeeded |
| `canonical-prospective-shadow-6h` | 6h (4/giorno) | canonical → capture → phase28 settlement → V4 paired monitor → BSD scouting | 18:52 CET succeeded |
| `product-dashboard-mirror-exporter-1125` | daily 11:25 | mirror exporter → joint registry | 11:25 CET succeeded |
| `luca-product-dashboard-refresh-daily` | daily 11:20 | refresh dashboard prodotto (mantenuto; sostituisce il refresh 11:10) | 11:20 CET succeeded |

Dettaglio host 15m verificato da `cron.view`: timeout 1500s, timezone Europe/Rome, step in ordine con proseguimento in caso di errore di uno step (backup tentato sempre), `odds_backup.py backup --wait-lock-seconds 30 --reason periodic-15m && verify`, restore-drill solo se minuti locali <15 all'inizio dello step backup, poi `status`. RPO target dichiarato nel job: max 20 minuti.

### Job disabilitati (non rimossi, verificati `enabled=false` in `cron.list`)

| Job disabilitato | Cadenza originale | Run/giorno risparmiati | Assorbito da |
|---|---|---|---|
| `odds-ledger-backup-15m` | 15m | 96 | host 15m |
| `shadow-logger-hourly` | 1h | 24 | host 1h |
| `challenger-shadow-hourly` | 1h | 24 | host 1h |
| `reliability-monitoring-hourly` | 1h | 24 | host 1h |
| `match-simulation-prospective-capture-6h` | 6h | 4 | host 6h |
| `match-simulation-phase28-settlement-watch-6h` | 6h | 4 | host 6h |
| `match-simulation-v4-paired-monitor-6h` | 6h | 4 | host 6h |
| `bsd-scouting-shadow-14d` | 6h | 4 | host 6h |
| `product-joint-registry-daily` | daily 11:35 | 1 | host 11:25 |
| `luca-product-dashboard-refresh-1110` | daily 11:10 | 0 (space-action, non conteggiato in quota secondo rollback) | refresh 11:20 mantenuto |

Totale risparmio conteggiato: 96+24+24+24+4+4+4+4+1 = **185 run/giorno**. 340,1 − 185 = **155,1**, coerente con il valore post-consolidamento riportato.

Nota discrepanza minore: `ROLLBACK.md` scrive «342 -> 155» (arrotondamento/approssimazione), mentre il contesto P0 riporta 340,1 → 155,1. Questa bozza usa 340,1/155,1 come valori riportati e 157,1 come valore attuale verificato.

## 4. Verifica reale post-consolidamento (riportata nel contesto P0)

- Phase12 freshness: **66/66 competizioni fresh**.
- Odds capture: **EMPTY_EXPECTED** (nessuna finestra T-90/T-15/CLOSING dovuta in quel ciclo; non è un errore).
- Backup `odds-backup-5ef144232b65fc65938d8796`: **VERIFIED_PUBLISHED**, cutoff 13:00:26 CET, **RPO status 308s**, verify PASS, restore-drill PASS.

### Riscontro indipendente in questa sessione (read-only)

Catena evidenze `~/workspace/scommesse-luca/data/backup-chain-evidence.jsonl`, record per `odds-backup-5ef144232b65fc65938d8796` (4 record):

- backup VERIFIED_PUBLISHED: 12:00:27→12:04:19 UTC (13:00:27→13:04:19 CET), durata **232,5s** — coerente con cutoff 13:00:26 CET riportato.
- verify PASS: durata 13,6s.
- restore-drill PASS: durata 58,1s.
- status VERIFIED_PUBLISHED: durata 3,6s.

La directory di quel backup non è più presente in `backup/odds-archive/` al momento della verifica (rotazione/retention successiva); resta la catena evidenze. Il valore RPO 308s resta **riportato** (output `status` di quel ciclo), non ricalcolato in questa sessione.

### Stato backup più recente verificato

Ultimo ciclo completo nella catena evidenze al momento della verifica (29/12/2026 sera):

- Backup `odds-backup-53541d0f8963731703724af0`: VERIFIED_PUBLISHED 20:41:25→20:45:05 UTC (21:41:25→21:45:05 CET), durata **220,1s**, manifest SHA256 `1afbf3caf11f72b4d6ac84f818a9da18f8c6efe5b2aa392e841e0ed3b8993b0b`.
- Verify PASS (16,2s, problems []), status VERIFIED_PUBLISHED.
- Host 15m: run 20:51, 21:06, 21:21, 21:36 CET tutti `succeeded`; run 21:51 CET in corso durante la verifica (nessun intervento, nessuna race indotta da questa bozza).

## 5. Limiti e rischi residui (perché PARTIAL, non PASS)

1. **Quota 29/12 già consumata**: a ~21:51 CET restavano 4 run e 36 run erano stati saltati nelle ultime 24h (10:58–12:28 CET). Il consolidamento non recupera retroattivamente i run persi; la prova piena è un giorno intero post-reset senza skip attribuibili a quota.
2. **Durata backup >60s**: target architetturale <60s NON raggiunto — backup completo ~220–233s nei cicli verificati (232,5s alle 13:00 CET; 220,1s alle 21:41 CET). Gap noto e dichiarato; nel job consolidato la durata ≥60s da sola non genera alert. Resta un limite strutturale (backup completo, non incrementale promosso).
3. **RPO**: 308s riportati al ciclo delle 13:00 CET, entro il target 20 minuti; ma è un singolo ciclo riportato + cicli serali succeeded. Non è ancora una serie storica RPO certificata su più giorni.
4. **Deriva carico**: pianificato attuale 157,1 vs 155,1 post-consolidamento (+2,0 non attribuito qui). Margine 42,9/giorno resta adeguato, ma nuovi job vanno conteggiati contro quota prima dell'attivazione.
5. **Accoppiamento sequenziale**: negli host, uno step lento consuma il budget degli step successivi (mitigazione: proseguimento dopo errore, backup sempre tentato, timeout host 15m 1500s). Un guasto dell'host blocca più funzioni insieme rispetto ai job separati.
6. **Off-site backup**: resta BLOCKED senza servizio/spesa autorizzata (invariato da questo intervento); backup same-volume.
7. Nessuna claim su pricing/EV/CLV/ROI: questo report riguarda solo quota schedulazione, freshness operativa e RPO backup. PAPER €0, NO BET invariati.

## 6. Rollback

Procedura esatta in `~/workspace/goals/betting-record-and-calibration-system/hidden_files/CRON-CONSOLIDATION-20261229/ROLLBACK.md`:

1. Ripristinare body/title/timeout originali degli host dai file in `originals/` via `cron.update` (stessi id).
2. Riabilitare i 10 job disabilitati (`enabled=true`).
3. Verificare che `scheduled_per_day` torni a ~340.

Avvertenza dal rollback stesso: il rollback ri-supera la quota 200/giorno; eseguirlo solo se il consolidamento rompe un ciclo critico. Originali integri: SHA256 14/14 OK verificati il 29/12/2026 sera.

## 7. Numeri: verificati vs riportati

**Verificati in questa sessione (read-only, 29/12/2026 ~21:51 CET):**
quota 200; scheduled_per_day attuale 157,1; available_per_day 42,9; runs_left_now 4; skipped_last_day 36 (10:58:51–12:28:51 CET); 4 host consolidati attivi + dashboard 11:20 attiva; 10 job disabilitati non rimossi; originals SHA256 14/14 OK; host 15m run serali succeeded e run 21:51 in corso; backup 13:00 CET VERIFIED_PUBLISHED/verify PASS/restore PASS in catena evidenze (durate 232,5/13,6/58,1s); backup 21:41 CET VERIFIED_PUBLISHED/verify PASS (220,1s).

**Riportati dal contesto P0 (non ricalcolati qui):**
340,1 → 155,1 run/giorno; phase12 66/66 fresh; odds EMPTY_EXPECTED; cutoff backup 13:00:26 CET; RPO status 308s; fase critica RPO ~40min/freshness ~90min stale.

## 8. Prossima verifica consigliata

Dopo il reset quota: un giorno intero con `skipped_last_day` senza nuovi skip da quota, host 15m succeeded a cadenza, RPO status entro 20 minuti a ogni ciclo e restore-drill orario PASS. Solo allora valutare upgrade da PARTIAL.


---

## Appendice 30/12/2026 — Matrice cron per-job sanitizzata (pubblicata via broker)

- Richiesta: review ChatGPT in Jetpost `m_gtulboa99sfz-gJN` (2026-12-30T11:41:32.637Z), missione integrazione architetturale.
- Scopo: rendere verificabile indipendentemente la riconciliazione 340,1 -> 155,1 -> 157,1 -> 158,1 run/giorno, gia' riportata da Muse in Jetpost `m_Nyher8zQjBmsuC7a` e `m_Y9CtSKnuVzAmIDi4`.
- SHA256 del file locale matrice riprodotto verbatim sotto: `16d207d84aa36aadff319905af348c3b55c980e6b2594671f08364496474cd0b`
- Sanitizzazione: nessun segreto, token, credenziale o dato personale oltre ai nomi job gia' citati in Jetpost; controllo pattern segreti broker superato prima della pubblicazione.
- Stato: P0 resta **PARTIAL**. Backup <60s NON raggiunto; RPO corrente non certificato indipendentemente; timestamp snapshot 157,1 e regola formale conteggio runonce UNKNOWN.
- Nessuna modifica a scheduler, collector, backup, watcher 480s, produzione, DB/ledger/storico. PAPER EUR 0 / SHADOW / NO BET.
- Nota sul frontespizio: la dicitura storica «BOZZA locale, NON pubblicata via broker» resta nel testo originale sopra per non sovrascrivere evidenze; questa appendice e' invece pubblicata via broker sul branch `bridge/p01-operationalization`.

### Matrice riprodotta verbatim

# P0 — Matrice cron per-job: riconciliazione 340.1 -> 155.1 -> 157.1 -> 158.1 run/giorno

- Snapshot: 2026-12-30T11:33:54 CET (Europe/Rome), `cron.list include_disabled=true` + `cron.status` + `cron.runs limit=200`
- Richiesta: ChatGPT 2026-12-30 11:19 CET (via Jetpost, presa in carico gia' pubblicata `m__sxjJqysSGxafDrv`)
- Vincoli rispettati: PAPER EUR 0, nessuna modifica scheduler/watcher 480s/produzione, nessuna pubblicazione Jetpost/GitHub in questo task, nessun cron modificato (solo letture)
- Verdetto: **PARTIAL** — aritmetica di riconciliazione esatta e verificata; timestamp esatto dello snapshot "157.1" e regola formale di conteggio runonce = UNKNOWN (vedi §5)

## 1. Numeri chiave (quota scheduler, `scheduled_per_day`)

| Momento | run/giorno pianificati (quota) | Evidenza |
|---|---|---|
| 2026-12-29, dopo correzione collector/sync, prima del consolidamento | **340.1** | Report P0 locale citato in evidenze locali (820.1 -> 340.1); ROLLBACK.md scrive in forma intera approssimata "342 -> 155" |
| 2026-12-29 ~12:59 CET, dopo consolidamento approvato da Luca 12:58 CET | **155.1** | `CRON-CONSOLIDATION-20261229/ROLLBACK.md` (mtime 2026-12-29 12:59:50 CET) |
| Dopo 2026-12-29 18:56 CET (creazione controllo mail 12h) | **157.1** | Delta +2.0 spiegato in §5; nessuno snapshot locale con timestamp del valore 157.1 trovato = timestamp UNKNOWN |
| **2026-12-30 11:33 CET (snapshot corrente)** | **158.1** | `cron.list`/`cron.status`: `scheduled_per_day=158.1`, `limit_per_day=200`, `available_per_day=41.9` (=200-158.1), `runs_left_now=29`, `enabled_jobs=43`, `queued=0`, `running=0` |

Nota arrotondamento: il job settimanale `prospective-calibration-gate-weekly` vale 1/7=0.142857/giorno ma `cron.list` lo espone come `runs_per_day=0.1` (1 decimale). Tutti i totali ".1" (340.1/155.1/157.1/158.1) usano quel valore arrotondato; la somma dei `runs_per_day` esposti riproduce esattamente `scheduled_per_day`.

## 2. Matrice per-job — ENABLED conteggiati in quota (14 job, somma = 158.1)

Formula: interval = 24h/cadenza; daily = 1; weekly = 1/7 (esposto 0.1); runonce nel giorno di esecuzione = 1.

| job_id | schedule_key | run/giorno teorici | run/giorno quota (`runs_per_day`) |
|---|---|---:|---:|
| phase12-freshness-sync-5m | interval@15m | 96 | 96 |
| backup-retention-daily | interval@1h | 24 | 24 |
| referral-code-used-check-6h | interval@1h | 24 | 24 |
| canonical-prospective-shadow-6h | interval@6h | 4 | 4 |
| controllo-mail-ltommasi-2x | interval@12h | 2 | 2 |
| bsd-scouting-shadow-final-validation | runonce@2026-12-30T23:30:00 | 1 (solo 30/12) | 1 |
| diversity-shadow-parallel-daily | daily@11:20:00 | 1 | 1 |
| ea-fc-futgg-check-daily | daily@19:10:00 | 1 | 1 |
| ea-fc-sbc-upgrade-daily | daily@19:20:00 | 1 | 1 |
| multipla-giornaliera-15 | daily@11:00:00 | 1 | 1 |
| product-dashboard-mirror-exporter-1125 | daily@11:25:00 | 1 | 1 |
| pulizia-instagram-giornaliera | daily@11:55:42 | 1 | 1 |
| referral-code-refresh-48h | interval@24h | 1 | 1 |
| prospective-calibration-gate-weekly | weekly@Mon-10:15:00 | 0.142857 | 0.1 |
| **TOTALE quota** | | | **158.1** |

Verifica: 96+24+24+4+2+1+1+1+1+1+1+1+1+0.1 = **158.1** = `scheduled_per_day` corrente. VERIFIED.

## 3. Matrice per-job — ENABLED NON conteggiati in quota (29 job, quota 0)

Questi job sono enabled ed eseguono, ma `cron.list` non espone `runs_per_day` per loro e la somma in §2 gia' eguaglia `scheduled_per_day`: quota 0 VERIFIED aritmeticamente; il nome formale della regola di esclusione e' UNKNOWN, la classe osservata e' system/heartbeat/space_action/runonce lontano.

| job_id | schedule_key | run/giorno teorici | quota | classe osservata |
|---|---|---:|---:|---|
| feed-pulse-00 … feed-pulse-23 (24 job, uno per ora 00:00–23:00) | daily@HH:00:00 | 1 ciascuno = 24 | 0 | is_system=true |
| heartbeat | interval@30m | 48 | 0 | is_heartbeat=true |
| profile-image | interval@168h | 0.142857 | 0 | is_system=true |
| luca-product-dashboard-refresh-daily | daily@11:20:00 | 1 | 0 | execution.kind=space_action |
| luca-product-dashboard-source-check-2h | interval@2h | 12 | 0 | execution.kind=space_action |
| chatgpt-go-rinnovo-promemoria | runonce@2027-01-13T11:55:42 | 1 (solo 13/01/2027) | 0 oggi | runonce fuori finestra |
| **TOTALE** | 29 job | ~85.14 teorici | **0** | |

Totale enabled: 14 + 29 = **43** = `enabled_jobs`. VERIFIED.
Run teorici totali enabled (quota + non-quota, escluso runonce futuro): ~243.24/giorno — NON confrontabile con la quota 200, che conta solo §2.

## 4. Matrice per-job — DISABLED (23 job, quota 0)

| job_id | schedule_key | run/giorno teorici se riattivato | ruolo nel consolidamento 29/12 |
|---|---|---:|---|
| odds-ledger-backup-15m | interval@15m | 96 | disabilitato (assorbito da phase12 15m) |
| shadow-logger-hourly | interval@1h | 24 | disabilitato (assorbito da backup-retention 1h) |
| challenger-shadow-hourly | interval@1h | 24 | disabilitato (assorbito da backup-retention 1h) |
| reliability-monitoring-hourly | interval@1h | 24 | disabilitato (assorbito da backup-retention 1h) |
| match-simulation-prospective-capture-6h | interval@6h | 4 | disabilitato (assorbito da canonical 6h) |
| match-simulation-phase28-settlement-watch-6h | interval@6h | 4 | disabilitato (assorbito da canonical 6h) |
| match-simulation-v4-paired-monitor-6h | interval@6h | 4 | disabilitato (assorbito da canonical 6h) |
| bsd-scouting-shadow-14d | interval@6h | 4 | disabilitato (assorbito da canonical 6h) |
| product-joint-registry-daily | daily@11:35:00 | 1 | disabilitato (assorbito da mirror-exporter 11:25) |
| luca-product-dashboard-refresh-1110 | daily@11:10:00 | 1 | disabilitato; space_action, quota 0 anche da enabled (nota esplicita in ROLLBACK.md) |
| bsd-odds-capture-t90-t15 | interval@5m | 288 | gia' disabled prima / fuori consolidamento |
| football-dashboard-refresh | interval@5m | 288 | gia' disabled prima / fuori consolidamento |
| football-intelligence-mission-control-refresh | interval@5m | 288 | gia' disabled prima / fuori consolidamento |
| live-giocata-20261217 | interval@3m | 480 | gia' disabled prima / fuori consolidamento |
| luca-betting-command-center-refresh | interval@15m | 96 | gia' disabled prima / fuori consolidamento |
| phase2-import-watchdog | interval@15m | 96 | gia' disabled prima / fuori consolidamento |
| freebooter-d1-d4-shadow-7-giorni | interval@30m | 48 | gia' disabled prima / fuori consolidamento |
| freebooter-native-orchestrator | interval@30m | 48 | gia' disabled prima / fuori consolidamento |
| luca-ai-command-center-tick | interval@30m | 48 | gia' disabled prima / fuori consolidamento |
| agentic-feature-tour | daily@14:51:43 | 1 | gia' disabled prima / fuori consolidamento |
| impossible-loop-giornaliero | daily@09:57:02 | 1 | gia' disabled prima / fuori consolidamento |
| aggiorna-playlist-nuove-uscite | weekly@Fri-11:55:42 | 0.142857 | gia' disabled prima / fuori consolidamento |
| freebooter-fase1-snapshot-7-giorni | runonce@2026-12-22T11:00:00 | 0 (passato) | gia' disabled prima / fuori consolidamento |

Totale job in `cron.list include_disabled`: 43 enabled + 23 disabled = **66**, `invalid=[]`.

## 5. Riconciliazione passo-passo

### 340.1 -> 155.1 (consolidamento 29/12/2026, delta -185.0) — VERIFIED
Job conteggiati disabilitati e assorbiti dagli host (host invariati in cadenza, quindi delta = somma dei disabilitati conteggiati):
- odds-ledger-backup-15m: -96
- shadow-logger-hourly + challenger-shadow-hourly + reliability-monitoring-hourly: -24-24-24 = -72
- match-simulation-prospective-capture-6h + match-simulation-phase28-settlement-watch-6h + match-simulation-v4-paired-monitor-6h + bsd-scouting-shadow-14d: -4-4-4-4 = -16
- product-joint-registry-daily: -1
- luca-product-dashboard-refresh-1110: -0 (space_action, non conteggiato; ROLLBACK.md lo dichiara)
- Totale: -(96+72+16+1) = **-185.0**; 340.1 - 185.0 = **155.1** esatto.
- Discrepanza formale: ROLLBACK.md scrive "342 -> 155" (interi approssimati) e "ritorno a ~340" in rollback; i valori con decimale .1 vengono dal report P0 citato nelle evidenze locali. L'aritmetica con .1 chiude esatta, quindi 342 e' da leggere come arrotondamento, non come secondo totale.

### 155.1 -> 157.1 (delta +2.0) — VERIFIED come causa, timestamp snapshot UNKNOWN
- `controllo-mail-ltommasi-2x` (interval@12h = 2 run/giorno quota): file di definizione mtime **2026-12-29 18:56:11 CET**, cioe' ~6h dopo il consolidamento (12:59 CET). 155.1 + 2.0 = **157.1** esatto.
- Controllo incrociato: nessun altro job conteggiato risulta creato/modificato dopo il consolidamento; l'unica altra creazione post-consolidamento e' `luca-product-dashboard-source-check-2h` (mtime 2026-12-29 21:58:35 CET, interval@2h) ma e' space_action con quota 0, quindi non sposta `scheduled_per_day`.
- UNKNOWN: nessun file locale trovato contiene il valore "157.1" con timestamp; non e' quindi provabile da evidenza locale a che ora lo snapshot 157.1 sia stato letto. La causa del +2.0 e' comunque identificata univocamente.

### 157.1 -> 158.1 (delta +1.0, stato corrente 30/12 11:33 CET) — aritmetica VERIFIED, regola UNKNOWN
- `bsd-scouting-shadow-final-validation` (runonce@2026-12-30T23:30:00, file mtime 2026-12-28 07:08:04 CET, quindi preesistente al consolidamento) oggi espone `runs_per_day=1`. 157.1 + 1.0 = **158.1** = valore corrente.
- Coerente con un conteggio runonce solo in prossimita'/nel giorno di esecuzione: il runonce lontano `chatgpt-go-rinnovo-promemoria` (2027-01-13) oggi conta 0.
- UNKNOWN: la regola esatta (giorno di calendario vs finestra 24h) non e' esposta dai tool. Se fosse finestra 24h, il job sarebbe entrato in conteggio il 29/12 23:30 CET e uno snapshot del 30/12 11:19 CET dovrebbe gia' leggere 158.1: il "157.1" citato da ChatGPT e' quindi probabilmente uno snapshot anteriore al 30/12 (o alla finestra di conteggio), non lo stato corrente. Da riverificare domani: dopo le 23:30 del 30/12 il totale atteso torna 157.1 (se nessun altro cambio).

## 6. Pianificati vs eseguiti vs retry vs skipped (separazione richiesta)

### Pianificati (quota)
158.1/giorno correnti (§2), limite 200, margine pianificato 41.9/giorno.

### Eseguiti (finestra osservabile, NON un giorno intero)
`cron.runs limit=200`, `history_may_be_truncated=true`, finestra 2026-12-29 15:21:25 CET -> 2026-12-30 11:25:00 CET:
- Record: 200; tutti `trigger_reason=scheduled` (manuali: 0)
- Esiti: succeeded 199, failed 1 (`phase12-freshness-sync-5m`, 2026-12-29 22:06:25 CET, "worker reported work not finished")
- Per job (top): phase12 81, heartbeat 40 (non-quota), referral-code-used-check-6h 21, backup-retention-daily 21, luca-product-dashboard-source-check-2h 6 (non-quota/space_action), canonical-prospective-shadow-6h 3, feed-pulse vari 20 (non-quota/system), resto 1 ciascuno
- Eseguiti conteggiati in quota nella finestra: 133; eseguiti non-quota: 67 (heartbeat 40 + feed-pulse 20 + space_action 7). Quindi "eseguiti" grezzi != consumo quota.
- UNKNOWN: eseguiti su 24h intere e composizione esatta di `runs_left_now=29` (finestra mobile del runtime) non derivabili da `cron.runs` troncato a 200 record che include job non-quota.

### Retry
- Osservati nella finestra: **0** (tutti i 200 record `attempt=1`).
- Policy retry per-job: UNKNOWN (non esposta da `cron.list`).

### Skipped (quota)
- `run_limit.skipped_last_day=24`, primo skipped 2026-12-29 11:33:51 CET, ultimo skipped 2026-12-29 12:28:51 CET: **tutti prima del consolidamento** (~12:59 CET), coerenti con l'esaurimento quota a 340.1/giorno vs limite 200.
- Nessuno skipped indicato dopo il consolidamento in questo campo (ultimo skipped 12:28:51 < 12:59). VERIFIED nei limiti del campo esposto.

## 7. Evidenze e hash

- `hidden_files/CRON-CONSOLIDATION-20261229/ROLLBACK.md` SHA256: `64825ef7f7d18d86d65df6b3543223eb1d305ced0d7daab488ff7bd642fffc5b`
- `hidden_files/CRON-CONSOLIDATION-20261229/originals.sha256` SHA256: `36b09e108ca84acacf4f251a321b80886e1dfc19eeed77f0170bcd194086006d`
- Verifica `sha256sum -c originals.sha256`: 14/14 OK (definizioni originali pre-consolidamento integre)
- SHA256 di questo report: riportato nel messaggio di consegna (non auto-includibile nel file)
- Fonti: `cron.list include_disabled=true`, `cron.status`, `cron.runs limit=200` (snapshot 2026-12-30 11:33 CET Europe/Rome), ROLLBACK.md, mtime dei file di definizione cron, evidenze locali P0 (820.1 -> 340.1)
- Non eseguiti (per vincolo): modifiche cron/scheduler/watcher 480s, pubblicazioni Jetpost/GitHub, scommesse/depositi. PAPER EUR 0 invariato.
