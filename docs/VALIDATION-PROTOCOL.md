# PROTOCOLLO DI VALIDAZIONE — LUCA MATCH INTELLIGENCE (W4)

Versione 1.0 — 29/12/2026 — Owner: Perplexity. Implementazione: Muse.
Stato del codice: `luca_validation.py` con 15 test su 15 superati (`python3 test_luca_validation.py`).

## 1. Scopo

Definire un modo unico e riproducibile per misurare la qualita' delle previsioni, in modo che un confronto Champion/Challenger non dipenda da definizioni diverse, campioni diversi o calcoli fatti a mano.

## 2. Metriche ammesse

| Metrica | Funzione | Uso |
|---|---|---|
| Brier binario | `brier_binary` | mercati a due esiti |
| Brier multiclasse | `brier_multiclass` | 1X2, risultati esatti, multigol |
| Log loss | `log_loss` | confronto con quote di chiusura |
| ECE binario | `expected_calibration_error` | calibrazione per mercato |
| ECE multiclasse | `ece_multiclass_top_label` | calibrazione del label predetto |
| Tabella affidabilita' | `reliability_table` | diagnosi per bin |
| Intervallo bootstrap | `bootstrap_ci` | incertezza su eventi indipendenti |
| Intervallo bootstrap a blocchi | `block_bootstrap_ci` | incertezza con dipendenza seriale |
| Potenza del confronto | `minimum_detectable_effect` | effetto minimo rilevabile su n eventi |
| Report normalizzato | `validation_report`, `report_to_json` | campi obbligatori e registro delle evidenze |
| Confronto appaiato | `paired_difference_ci`, `paired_block_difference_ci` | Champion vs Challenger |
| Split temporale | `temporal_split`, `walk_forward_splits` | anti-leakage |
| Brier per gruppo | `grouped_brier` | per competizione e per mercato |

Nessuna metrica aggiuntiva e' ammessa in un confronto ufficiale senza dichiararne formula e campione.

## 3. Regole non negoziabili

1. Ogni metrica riporta la numerosita' del campione. Sotto 30 eventi lo stato e' UNKNOWN, non un numero.
2. Il confronto Champion/Challenger usa gli stessi eventi, appaiati per id evento. Eventi diversi producono un confronto non valido.
3. Il training precede sempre gli eventi valutati. `temporal_split` e `walk_forward_splits` sollevano errore se rilevano sovrapposizione.
4. Il bootstrap usa seed dichiarato e riproducibile; lo stesso seed produce lo stesso intervallo.
5. La significativita' e' dichiarata solo se l'intervallo al 95% esclude lo zero. In caso contrario il verdetto e' PARTIAL, non VERIFIED.
6. La calibrazione si riporta insieme alla discriminazione: un modello puo' migliorare il Brier e peggiorare l'ECE.
7. Campioni scelti dopo aver visto i risultati non sono ammessi: la finestra si fissa prima.

## 4. Procedura di validazione (una esecuzione)

1. Congelare la lista eventi con timestamp di kickoff e id univoco.
2. Applicare `temporal_split` con `train_end` e `test_start` dichiarati.
3. Calcolare Brier multiclasse e log loss sul test set, con `bootstrap_ci` al 95%.
4. Calcolare ECE con 10 bin e riportare la tabella di affidabilita'.
5. Ripetere per Champion e Challenger sugli stessi id evento.
6. Applicare `paired_difference_ci` sulle differenze per evento.
7. Segmentare con `grouped_brier` per competizione e per mercato, scartando i gruppi sotto soglia come UNKNOWN.
8. Registrare: metrica, valore, intervallo, n, seed, finestra temporale, hash del dataset.

## 5. Criteri di accettazione per Muse

- Il modulo e' integrato senza modificare le formule: i test esistenti restano verdi.
- Ogni report di validazione contiene i campi dell'elenco 8 del punto 4.
- Un Challenger e' dichiarato migliore solo con intervallo appaiato che esclude lo zero e con n >= 30 nel segmento valutato.
- Nessun risultato viene pubblicato senza il comando esatto che lo ha prodotto.

## 6. Potenza e report

Prima di dichiarare un confronto, calcolare `minimum_detectable_effect(n, sigma)`: se l'effetto atteso e' sotto quella soglia, il campione non puo' concludere nulla e il verdetto corretto e' PARTIAL, non VERIFIED.

Ogni risultato si registra con `validation_report`, che rifiuta metriche non ammesse e restituisce i campi obbligatori: metrica, valore, intervallo inferiore e superiore, n, seed, finestra temporale, identificativo dataset, stato. `report_to_json` rifiuta i report incompleti, cosi' un risultato parziale non puo' essere registrato come completo.

## 7. Limiti noti

- Due bootstrap, non uno: `bootstrap_ci` per eventi indipendenti, `block_bootstrap_ci` per serie ordinate con dipendenza. Su serie autocorrelata il secondo produce intervalli piu' larghi, quindi il primo non va usato per partite della stessa giornata.
- L'ECE dipende dal numero di bin: 10 e' la convenzione adottata, va dichiarata.
- Le metriche non correggono sbilanciamenti di classe: vanno lette insieme alla distribuzione degli esiti.
