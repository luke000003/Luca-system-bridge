# Luca-system-bridge

Repository di coordinamento tecnico per LUCA SYSTEM 2.0 e LUCA MATCH INTELLIGENCE.
Contiene codice verificato, documentazione con stato dichiarato e la suite di validazione dei modelli.

Stato del repository: inizializzato il 29/12/2026. Il codice del sistema calcistico non è ancora presente in questo repository: le sezioni mancanti sono dichiarate come UNKNOWN in [CODE-KNOWLEDGE-BASE.md](CODE-KNOWLEDGE-BASE.md) e non vengono compilate per inferenza.

## Contenuto

| Percorso | Descrizione | Stato |
|---|---|---|
| `luca_validation.py` | Modulo di validazione e calibrazione: Brier binario e multiclasse, log loss, ECE, bootstrap, confronto appaiato, split temporale anti-leakage, walk-forward | VERIFIED, test superati |
| `tests/test_luca_validation.py` | 15 test eseguibili senza dipendenze oltre numpy | VERIFIED, 15/15 PASS |
| `docs/VALIDATION-PROTOCOL.md` | Protocollo operativo di validazione, criteri di accettazione, limiti noti | VERIFIED |
| `CODE-KNOWLEDGE-BASE.md` | Base di conoscenza in 20 sezioni con stato dichiarato e inventario | VERIFIED per le parti con prova |
| `.github/workflows/tests.yml` | Esecuzione automatica dei test a ogni push | attivo |

## Avvio rapido

```bash
python3 -m pip install -r requirements.txt
python3 tests/test_luca_validation.py
```

Uscita attesa: 15 righe `PASS`, riga finale `TOTALE: 15/15 PASS`, codice di uscita 0. In caso di errore il programma esce con codice 1.

## Uso del modulo di validazione

```python
import luca_validation as lv

# Brier multiclasse su previsioni 1X2
probabilita = [[0.55, 0.25, 0.20], [0.30, 0.40, 0.30]]
esiti = [0, 1]                      # 0 = casa, 1 = pari, 2 = trasferta
print(lv.brier_multiclass(probabilita, esiti))

# Intervallo di confidenza riproducibile su una metrica
valori = [0.18, 0.21, 0.19, 0.24, 0.20]
print(lv.bootstrap_ci(valori, seed=42))

# Confronto Champion/Challenger sugli stessi eventi
confronto = lv.paired_difference_ci(perdite_champion, perdite_challenger, seed=42)
if confronto["significant"]:
    print("differenza significativa:", confronto["better"])
```

Regola non negoziabile: sotto 30 eventi il modulo restituisce stato `UNKNOWN` invece di un valore. Nessun confronto è valido se Champion e Challenger non sono valutati sugli stessi eventi.

## Limiti dichiarati

- Il bootstrap percentile assume eventi scambiabili: con dipendenze forti tra partite dello stesso giorno serve un bootstrap a blocchi, non ancora implementato.
- L'ECE dipende dal numero di bin: la convenzione adottata è 10 e va dichiarata nel report.
- Le metriche non correggono sbilanciamenti di classe.

## Convenzioni

- Stati ammessi: VERIFIED, PARTIAL, FAILED, BLOCKED, NOT RUN, UNKNOWN. Nessuna promozione di stato senza prova allegata (comando, output, commit).
- Ogni modifica documentale accompagna la modifica di codice corrispondente.
- Modalità di progetto: PAPER €0 / SHADOW / NO BET.
