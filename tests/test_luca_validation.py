"""Test eseguibili per luca_validation.py — nessuna dipendenza oltre numpy.

Uso: python3 test_luca_validation.py
Ogni test stampa PASS con il valore misurato, cosi' l'output e' evidenza riproducibile.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import luca_validation as lv

results = []


def check(name, condition, detail=""):
    results.append((name, bool(condition), detail))
    print(f"{'PASS' if condition else 'FAIL'} | {name} | {detail}")


# 1. Brier binario: previsioni perfette -> 0
p = [0.0, 1.0, 0.0, 1.0]
y = [0, 1, 0, 1]
check("brier_binary perfetto = 0", lv.brier_binary(p, y) == 0.0, f"{lv.brier_binary(p, y):.6f}")

# 2. Brier binario: probabilita' costante 0.5 con esiti bilanciati -> 0.25
p = [0.5] * 100
y = [0, 1] * 50
b = lv.brier_binary(p, y)
check("brier_binary costante 0.5 = 0.25", abs(b - 0.25) < 1e-12, f"{b:.6f}")

# 3. Brier multiclasse: uniforme su 3 classi -> 2/3
P = [[1 / 3, 1 / 3, 1 / 3]] * 30
y = [0, 1, 2] * 10
bm = lv.brier_multiclass(P, y)
check("brier_multiclass uniforme 3 classi = 0.6667", abs(bm - 2 / 3) < 1e-9, f"{bm:.6f}")

# 4. Log loss: uniforme su 3 classi -> ln(3)
ll = lv.log_loss(P, y)
check("log_loss uniforme 3 classi = ln3", abs(ll - np.log(3)) < 1e-9, f"{ll:.6f}")

# 5. Log loss finita anche con probabilita' zero sulla classe vera
ll0 = lv.log_loss([[1.0, 0.0], [0.0, 1.0]], [1, 1])
check("log_loss con p=0 resta finita", np.isfinite(ll0), f"{ll0:.3f}")

# 6. ECE piccola su previsioni calibrate, grande su sovraconfidenti
rng = np.random.default_rng(7)
n = 20000
true_p = rng.uniform(0.05, 0.95, n)
outcomes = (rng.uniform(0, 1, n) < true_p).astype(int)
ece_cal = lv.expected_calibration_error(true_p, outcomes, n_bins=10)
overconf = np.clip(0.5 + (true_p - 0.5) * 2.2, 0.001, 0.999)
ece_over = lv.expected_calibration_error(overconf, outcomes, n_bins=10)
check("ECE calibrato < ECE sovraconfidente", ece_cal < ece_over, f"cal={ece_cal:.4f} vs over={ece_over:.4f}")
check("ECE calibrato sotto 0.02", ece_cal < 0.02, f"{ece_cal:.4f}")

# 7. Bootstrap riproducibile con lo stesso seed
vals = rng.normal(0.4, 0.1, 500)
ci1 = lv.bootstrap_ci(vals, seed=11)
ci2 = lv.bootstrap_ci(vals, seed=11)
check("bootstrap riproducibile", ci1 == ci2, f"[{ci1['low']:.4f}, {ci1['high']:.4f}]")
check("bootstrap contiene la stima", ci1["low"] <= ci1["estimate"] <= ci1["high"], f"est={ci1['estimate']:.4f}")

# 8. Confronto appaiato: modello B realmente peggiore -> differenza positiva significativa
n = 800
pA = rng.uniform(0.2, 0.8, n)
pB = np.clip(pA + rng.normal(0, 0.05, n) + 0.25, 0.01, 0.99)
yB = (rng.uniform(0, 1, n) < pA).astype(int)
per_A = (pA - yB) ** 2
per_B = (pB - yB) ** 2
cmp = lv.paired_difference_ci(per_A, per_B, seed=5)
check("confronto appaiato rileva B peggiore", cmp["significant"] and cmp["estimate"] > 0,
      f"diff={cmp['estimate']:.4f} CI=[{cmp['low']:.4f},{cmp['high']:.4f}] better={cmp['better']}")

# 9. Split temporale: leakage rifiutato
timestamps = ["2026-12-01T10:00:00", "2026-12-02T10:00:00", "2026-12-03T10:00:00", "2026-12-04T10:00:00"]
try:
    lv.temporal_split(timestamps, train_end="2026-12-05T00:00:00", test_start="2026-12-03T00:00:00")
    leaked = True
except ValueError as e:
    leaked = False
    msg = str(e)
check("leakage temporale bloccato", not leaked, msg)

train, test = lv.temporal_split(timestamps, "2026-12-02T23:59:59", "2026-12-03T00:00:00")
check("split temporale corretto", len(train) == 2 and len(test) == 2, f"train={len(train)} test={len(test)}")

# 10. Walk-forward: train sempre precedente al test in ogni fold
ts = [f"2026-11-{d:02d}T12:00:00" for d in range(1, 29)]
folds = lv.walk_forward_splits(ts, n_folds=4)
ok_order = all(max(ts[i] for i in tr) < min(ts[j] for j in te) for tr, te in folds)
check("walk-forward ordinato nel tempo", ok_order, f"fold={len(folds)}")

# 11. Soglia minima: campione piccolo -> UNKNOWN, non un numero
small = [[0.6, 0.3, 0.1]] * 5
ys = [0] * 5
res = lv.grouped_brier(small, ys, ["serie_a"] * 5, min_sample=30)
check("campione sotto soglia = UNKNOWN", res["serie_a"].status == "UNKNOWN" and res["serie_a"].value is None,
      f"status={res['serie_a'].status} n={res['serie_a'].n}")

# 12. Probabilita' non normalizzate rifiutate
try:
    lv.brier_multiclass([[0.5, 0.5, 0.5]], [0])
    rejected = False
except ValueError:
    rejected = True
check("probabilita' non normalizzate rifiutate", rejected, "ValueError atteso")

failed = [r for r in results if not r[1]]
print(f"\nTOTALE: {len(results) - len(failed)}/{len(results)} PASS")
if failed:
    raise SystemExit(1)
