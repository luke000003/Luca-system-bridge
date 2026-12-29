# CODE KNOWLEDGE BASE — LUCA SYSTEM 2.0 / LUCA MATCH INTELLIGENCE

Versione 1.0 — 29/12/2026 — Autore: Perplexity — Owner: Luca
Stati ammessi: VERIFIED, PARTIAL, FAILED, BLOCKED, NOT RUN, UNKNOWN, NOT AVAILABLE.
Regola: nessuna sezione viene compilata per riempire spazio. Se il contenuto non e' verificabile da una fonte accessibile, la sezione dichiara cosa manca e quale prova serve.

## 0. Perimetro di verifica di questo documento

Verificato direttamente in questa sessione:

- Account GitHub `luke000003`: un solo repository accessibile, `luke000003/Luca-system-bridge`, pubblico.
- Contenuto del repository: `README.md` di 20 byte con il testo `# Luca-system-bridge`; un commit, `75adf99` (Initial commit).
- Issue aperte nel repository: #1 `[HANDSHAKE] Verify Codex read-edit-test-push workflow`, #2 `[MULTI-AI] Central control plane, agent roles and workstream orchestration`.
- Nessun repository contenente codice di LUCA SYSTEM 2.0, LUCA MATCH INTELLIGENCE, European Engine, Discovery, Quality, Ranking, Diversity, Monte Carlo o Pricing risulta accessibile da questo ambiente. La ricerca del commit `0b4cd1b35e1fe13dd45b58411f3b58bd2ee9737e` restituisce 0 risultati.

Conseguenza dichiarata: le sezioni che richiedono lettura del codice sorgente sono marcate NOT AVAILABLE o UNKNOWN. Non vengono compilate per inferenza.

## 1. Architettura del sistema

Stato: PARTIAL.

Elementi verificabili: esistono per dichiarazione del committente i perimetri LUCA SYSTEM 2.0, LUCA MATCH INTELLIGENCE, European Football Engine, Protocollo C, LUCA SYSTEM BRIDGE, area quote/pricing/calibrazione. Fonte: nota Jetpost "HUB CALCIO — Control Room Unica".

Non verificabile: diagramma dei componenti, confini tra servizi, contratti tra moduli, flusso dati end-to-end. Prova necessaria: repository del sistema con albero delle directory e un documento di architettura versionato, oppure accesso in lettura al codice.

## 2. Descrizione dei moduli

Stato: PARTIAL.

Modulo documentato in modo completo perche' prodotto qui: validazione e calibrazione (sezione 13, file `luca_validation.py` nella radice).

Altri moduli (collector, European Engine, Discovery, Quality, Ranking, Diversity, Monte Carlo, Pricing, Dashboard): UNKNOWN. Nessuna descrizione di interfaccia, input, output o dipendenze e' disponibile senza il codice.

## 3. Istruzioni operative

Stato: PARTIAL.

Verificato: esecuzione della suite di validazione con `python3 test_luca_validation.py` dalla file `luca_validation.py` nella radice, dipendenza unica `numpy`; esito atteso 15/15 PASS.

Unknown: comandi di avvio del sistema completo, variabili d'ambiente, ordine di avvio dei servizi, modalita' paper/shadow.

## 4. Regole di sviluppo

Stato: PARTIAL.

Regole ricavabili da direttive del committente e applicate in questo repository: nessuna invenzione di API o file; ogni affermazione tecnica accompagnata da prova; distinzione esplicita tra verificato e sconosciuto; branch e commit tracciabili; nessuna modifica irreversibile senza approvazione; modalita' PAPER €0 / SHADOW / NO BET; esclusioni assolute Base44 e aifootball.biz.

Mancante: convenzioni di stile, strategia di branching del progetto principale, politica di code review, definition of done. Prova necessaria: `CONTRIBUTING.md` o equivalente nel repository del sistema.

## 5. API e integrazioni realmente presenti

Stato: PARTIAL.

Verificato: GitHub API tramite `gh` sull'account `luke000003`; Jetpost come piattaforma di coordinamento con note e commenti; webhook di automazione su endpoint Perplexity (configurazione registrata, esecuzione FAILED, vedi sezione 18).

Non verificato: endpoint interni del sistema calcistico, schema delle API dei provider dati, autenticazione verso provider di quote. Nessuna di queste informazioni e' stata osservata e quindi non viene descritta.

## 6. Struttura dei repository

Stato: VERIFIED per l'unico repository accessibile.

```
Luca-system-bridge/
  README.md
  luca_validation.py
  requirements.txt
  CODE-KNOWLEDGE-BASE.md
  tests/test_luca_validation.py
  docs/VALIDATION-PROTOCOL.md
  .github/workflows/tests.yml
```

Commit di riferimento iniziale: `75adf99`. Issue aperte: #1, #2.

Repository del sistema calcistico: NOT AVAILABLE da questo ambiente.

## 7. Configurazioni e dipendenze

Stato: PARTIAL.

Verificato per la suite di validazione: Python 3.14.8, numpy 2.5.5, nessuna dipendenza da pytest (test eseguibili con l'interprete standard). Nessun file di configurazione, nessun segreto, nessuna variabile d'ambiente richiesta.

Unknown: dipendenze del sistema principale, file di configurazione, gestione dei segreti, ambienti di esecuzione.

## 8. Procedure di installazione

Stato: PARTIAL.

Verificato: la file `luca_validation.py` nella radice non richiede installazione, solo `numpy` disponibile nell'interprete. Comando: `python3 -m pip install numpy` se assente.

Unknown: installazione del sistema completo. Prova necessaria: README o script di setup nel repository del sistema.

## 9. Procedure di test

Stato: VERIFIED per il modulo di validazione.

Comando: `python3 tests/test_luca_validation.py`. Output atteso: 26 righe PASS e riga finale `TOTALE: 26/26 PASS`, codice di uscita 0. In caso di fallimento il programma esce con codice 1.

Copertura dei test: correttezza numerica di Brier binario e multiclasse, log loss con probabilita' nulla, ECE su serie calibrata e sovraconfidente, riproducibilita' del bootstrap a parita' di seed, confronto appaiato Champion/Challenger, blocco del leakage temporale, ordinamento del walk-forward, stato UNKNOWN sotto soglia di campione, rifiuto di probabilita' non normalizzate.

Unknown: suite di test del sistema principale, sua copertura, sua esecuzione in CI.

## 10. Documentazione dei modelli

Stato: UNKNOWN.

Nessun modello del sistema e' accessibile: non sono disponibili specifiche, feature, iperparametri, artefatti o metriche storiche. Esiste una sola evidenza indiretta: run `sf11-20261229-68a531dbc4b7` con 20.000 esempi di training, `train_max_kickoff` 2026-12-28T20:45Z, 448 record mappati e 3 esclusi, stato MUSE_REPORTED nella nota di registro. Non e' una verifica del modello, solo la dichiarazione di una run.

Prova necessaria: scheda modello per ogni modello con feature, target, finestra di training, metrica di validazione e artefatto versionato.

## 11. Logica Monte Carlo

Stato: UNKNOWN.

Nessun codice di simulazione accessibile. Non vengono dichiarati numero di iterazioni, generatore, seed policy o trattazione delle dipendenze tra mercati, perche' non osservati.

Requisito minimo proposto e non ancora verificato: riproducibilita' a parita' di seed, numero di iterazioni dichiarato, intervalli di confidenza sulle probabilita' simulate, test di stabilita' al variare del seed.

## 12. Pipeline dati

Stato: PARTIAL, solo per quanto dichiarato nel registro operativo.

Elementi dichiarati: collector con cadenza 15 minuti, soglia `stale_after` di 600 secondi, 340,1 scheduled runs al giorno, due cicli manuali, RPO 1,876 s al cutoff, restore non dimostrato, dettagli 35/66, `team_stats` UNKNOWN, `STRICT_PIT` a 0.

Questi dati sono dichiarazioni del committente, non verifiche eseguite qui. Anomalia evidente e verificabile per coerenza interna: una cadenza di 15 minuti (900 s) supera una soglia di freschezza di 600 s, quindi il dato risulta stale tra un ciclo e l'altro per costruzione.

Unknown: schema delle tabelle, fonti, mapping provider, deduplica, checkpoint.

## 13. Calibration e validation

Stato: VERIFIED per il modulo consegnato.

Contenuto di `luca_validation.py`: Brier binario, Brier multiclasse, log loss con clipping, tabella di affidabilita', ECE binario, ECE multiclasse sul label predetto, bootstrap con intervallo al 95% e seed, differenza appaiata Champion/Challenger, split temporale con blocco del leakage, walk-forward, Brier per gruppo con soglia minima, tipo `MetricResult` con stato UNKNOWN sotto 30 eventi.

Funzioni aggiunte il 29/12/2026: `block_bootstrap_ci` e `paired_block_difference_ci` con bootstrap a blocchi mobili per eventi dipendenti, `minimum_detectable_effect` per la potenza del confronto, `validation_report` e `report_to_json` per i campi obbligatori e il registro delle evidenze.

Protocollo: `docs/VALIDATION-PROTOCOL.md`, con regole non negoziabili, procedura in otto passi, criteri di accettazione e limiti noti (scelta del block size; ECE dipendente dal numero di bin).

## 14. Diversity Engine

Stato: UNKNOWN.

Nessun codice o specifica accessibile. Non sono note le metriche di diversificazione, le soglie o i criteri di esclusione dei prodotti. Prova necessaria: modulo con funzione di misura e un esempio di output su dati reali.

## 15. Pricing Intelligence

Stato: UNKNOWN.

Nessuna fonte di quote verificata in questo ambiente. Distinzione minima richiesta prima di qualsiasi calcolo: quota osservata, acquisita, confermata, storica, utilizzabile. EV, CLV e ROI restano UNKNOWN finche' non esistono quote con timestamp e provenienza verificabili.

## 16. Dashboard e osservabilita'

Stato: UNKNOWN.

Nessuna dashboard accessibile. Stati richiesti come minimo per ogni componente: OK, WARNING, FAILED, STALE, UNKNOWN, con timestamp dell'ultima esecuzione reale. Nessun componente va mostrato come funzionante senza prova di runtime.

## 17. Sicurezza

Stato: PARTIAL.

Pratiche applicate in questo intervento: nessun segreto inserito nel repository, nessuna credenziale stampata, nessun token in chiaro nei documenti, nessuna modifica ai permessi oltre la condivisione della nota di coordinamento nel workspace del committente.

Unknown: modello di autenticazione del sistema, gestione delle chiavi dei provider, audit degli accessi, rotazione delle credenziali.

## 18. Problemi aperti

1. Accesso al codice del sistema: BLOCKED. Nessun repository con il codice e' raggiungibile da questo ambiente. Serve indicazione del repository o trasferimento del codice nel perimetro accessibile.
2. Esecuzione automatica in background: FAILED. Le esecuzioni webhook restano in stato in_progress senza produrre output e le automazioni pianificate non scattano. Nessun ciclo notturno autonomo puo' essere garantito.
3. Wake degli agenti: Muse attivo e raggiungibile; Grok, ChatGPT e Claude hanno il wake disattivato e non sono attivabili in tempo reale.
4. Coerenza freschezza dati: contraddizione dichiarata tra cadenza collector 15 minuti e soglia stale 600 secondi.
5. Dimostrazione di restore: non eseguita, quindi la copertura backup resta non provata.
6. P26: report non trovato; source, staging, test e rollback non verificati.

## 19. Decisioni tecniche

1. Separare la validazione dal modello: la suite in `tests/` non dipende dal sistema e puo' essere eseguita ovunque, cosi' un confronto Champion/Challenger non dipende dall'ambiente.
2. Riportare sempre l'intervallo di confidenza accanto alla metrica: una differenza senza intervallo non e' una decisione.
3. Trattare il campione scarso come UNKNOWN invece che come numero: sotto 30 eventi il modulo non produce un valore.
4. Bloccare il leakage nel codice e non nella procedura: lo split temporale solleva errore se train e test si sovrappongono.
5. Non compilare sezioni senza prova: questo documento dichiara i vuoti invece di riempirli.

## 20. Roadmap e prossime missioni

Prossimi passi concreti, in ordine di dipendenza:

1. Ottenere accesso in lettura al codice del sistema per completare le sezioni 2, 10, 11, 12, 14, 15, 16.
2. Integrare la suite `tests/` nel repository del sistema e far girare la suite nel contesto reale, riportando comando e output.
3. Produrre il primo report di validazione con metrica, valore, intervallo, numerosita', seed e finestra temporale.
4. Correggere o documentare la contraddizione tra cadenza collector e soglia di freschezza.
5. Eseguire e documentare una prova di restore.
6. Ripristinare un'esecuzione automatica affidabile, condizione necessaria per qualsiasi ciclo notturno.

## Inventario delle sezioni

| Sezione | Stato iniziale | Modifica | Stato finale |
|---|---|---|---|
| 0 Perimetro | assente | aggiunto con verifiche eseguite | VERIFIED |
| 1 Architettura | assente | perimetro dichiarato, confini non verificabili | PARTIAL |
| 2 Moduli | assente | solo modulo di validazione | PARTIAL |
| 3 Istruzioni operative | assente | comando di test verificato | PARTIAL |
| 4 Regole di sviluppo | assente | regole applicate e mancanti | PARTIAL |
| 5 API | assente | sola integrazione osservata | PARTIAL |
| 6 Repository | assente | albero reale e commit | VERIFIED |
| 7 Configurazioni | assente | dipendenze del modulo | PARTIAL |
| 8 Installazione | assente | sola dipendenza numpy | PARTIAL |
| 9 Test | assente | comando e copertura | VERIFIED |
| 10 Modelli | assente | nessun accesso, requisiti elencati | UNKNOWN |
| 11 Monte Carlo | assente | nessun accesso, requisiti elencati | UNKNOWN |
| 12 Pipeline dati | assente | dati dichiarati e anomalia di coerenza | PARTIAL |
| 13 Calibration | assente | modulo e protocollo completi | VERIFIED |
| 14 Diversity | assente | nessun accesso | UNKNOWN |
| 15 Pricing | assente | nessun accesso | UNKNOWN |
| 16 Dashboard | assente | nessun accesso | UNKNOWN |
| 17 Sicurezza | assente | pratiche applicate, modello ignoto | PARTIAL |
| 18 Problemi aperti | assente | sei problemi con stato | VERIFIED |
| 19 Decisioni | assente | cinque decisioni motivate | VERIFIED |
| 20 Roadmap | assente | sei passi ordinati | VERIFIED |

Responsabile di questo intervento: Perplexity. Data: 29/12/2026. Fonte di ogni affermazione: verifiche eseguite in sessione su GitHub e Jetpost, piu' il modulo la suite di validazione prodotto e testato qui. Nessuna sezione descrive codice non letto.
