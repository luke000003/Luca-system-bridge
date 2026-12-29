"""luca_validation.py — Metriche di validazione riproducibili per LUCA MATCH INTELLIGENCE.

Obiettivo: una base di calcolo unica, testabile e senza dipendenze oltre numpy,
per Brier score, log loss, ECE, curve di affidabilita', intervalli bootstrap e
confronto Champion/Challenger su eventi appaiati.

Regole di contratto:
- Nessuna metrica viene restituita senza numerosita' del campione.
- Con campione sotto la soglia minima la metrica vale None e lo stato e' "UNKNOWN".
- Il bootstrap e' riproducibile: stesso seed, stesso risultato.
- Le metriche multiclasse assumono probabilita' per classe che sommano 1 (tolleranza 1e-6).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Iterable, Sequence

import numpy as np

MIN_SAMPLE_DEFAULT = 30
EPS = 1e-15


# ---------------------------------------------------------------- metriche base

def brier_binary(p: Sequence[float], y: Sequence[int]) -> float:
    """Brier score per evento binario. Valori piu' bassi sono migliori."""
    p = np.asarray(p, dtype=float)
    y = np.asarray(y, dtype=float)
    _check_same_len(p, y)
    _check_range(p, 0.0, 1.0)
    _check_binary(y)
    return float(np.mean((p - y) ** 2))


def brier_multiclass(probs: Sequence[Sequence[float]], y: Sequence[int]) -> float:
    """Brier score multiclasse: somma sui K esiti di (p_k - o_k)^2, media sugli eventi."""
    P = np.asarray(probs, dtype=float)
    y = np.asarray(y, dtype=int)
    _check_probs_matrix(P, y)
    onehot = np.zeros_like(P)
    onehot[np.arange(len(y)), y] = 1.0
    return float(np.mean(np.sum((P - onehot) ** 2, axis=1)))


def log_loss(probs: Sequence[Sequence[float]], y: Sequence[int], eps: float = EPS) -> float:
    """Log loss multiclasse con clipping per evitare log(0)."""
    P = np.asarray(probs, dtype=float)
    y = np.asarray(y, dtype=int)
    _check_probs_matrix(P, y)
    picked = np.clip(P[np.arange(len(y)), y], eps, 1.0)
    return float(-np.mean(np.log(picked)))


# ------------------------------------------------------------ calibrazione

def reliability_table(
    probs: Sequence[float],
    outcomes: Sequence[int],
    n_bins: int = 10,
) -> list[dict]:
    """Tabella di affidabilita' binaria a bin di uguale ampiezza.

    Ogni riga: bin inferiore/superiore, n, probabilita' media prevista,
    frequenza osservata, differenza assoluta.
    """
    p = np.asarray(probs, dtype=float)
    y = np.asarray(outcomes, dtype=float)
    _check_same_len(p, y)
    _check_range(p, 0.0, 1.0)
    _check_binary(y)
    edges = np.linspace(0.0, 1.0, n_bins + 1)
    rows: list[dict] = []
    for i in range(n_bins):
        lo, hi = edges[i], edges[i + 1]
        last = i == n_bins - 1
        mask = (p >= lo) & (p <= hi) if last else (p >= lo) & (p < hi)
        n = int(mask.sum())
        rows.append(
            {
                "bin_low": float(lo),
                "bin_high": float(hi),
                "n": n,
                "mean_predicted": float(p[mask].mean()) if n else None,
                "observed_frequency": float(y[mask].mean()) if n else None,
                "abs_gap": float(abs(p[mask].mean() - y[mask].mean())) if n else None,
            }
        )
    return rows


def expected_calibration_error(
    probs: Sequence[float],
    outcomes: Sequence[int],
    n_bins: int = 10,
) -> float | None:
    """ECE binario pesato per numerosita'. None se il campione e' vuoto."""
    p = np.asarray(probs, dtype=float)
    n_total = p.size
    if n_total == 0:
        return None
    total = 0.0
    for row in reliability_table(probs, outcomes, n_bins=n_bins):
        if row["n"] and row["abs_gap"] is not None:
            total += (row["n"] / n_total) * row["abs_gap"]
    return float(total)


def ece_multiclass_top_label(
    probs: Sequence[Sequence[float]],
    y: Sequence[int],
    n_bins: int = 10,
) -> float | None:
    """ECE multiclasse sul label predetto (confidenza massima vs accuratezza)."""
    P = np.asarray(probs, dtype=float)
    y = np.asarray(y, dtype=int)
    _check_probs_matrix(P, y)
    conf = P.max(axis=1)
    correct = (P.argmax(axis=1) == y).astype(float)
    return expected_calibration_error(conf, correct, n_bins=n_bins)


# ------------------------------------------------------- bootstrap e confronti

def bootstrap_ci(
    values: np.ndarray,
    statistic: Callable[[np.ndarray], float] = np.mean,
    n_boot: int = 2000,
    level: float = 0.95,
    seed: int = 20260101,
) -> dict:
    """Intervallo bootstrap percentile riproducibile su un campione di valori per evento."""
    v = np.asarray(values, dtype=float)
    if v.size == 0:
        return {"estimate": None, "low": None, "high": None, "n": 0, "seed": seed}
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, v.size, size=(n_boot, v.size))
    stats = np.array([statistic(v[i]) for i in idx])
    alpha = (1.0 - level) / 2.0
    return {
        "estimate": float(statistic(v)),
        "low": float(np.quantile(stats, alpha)),
        "high": float(np.quantile(stats, 1.0 - alpha)),
        "n": int(v.size),
        "seed": seed,
        "level": level,
        "n_boot": n_boot,
    }


def paired_difference_ci(
    per_event_a: np.ndarray,
    per_event_b: np.ndarray,
    n_boot: int = 2000,
    level: float = 0.95,
    seed: int = 20260101,
) -> dict:
    """Confronto appaiato A vs B sullo stesso insieme di eventi.

    Convenzione: differenza = B - A. Per il Brier, valori negativi indicano che B e' migliore.
    """
    a = np.asarray(per_event_a, dtype=float)
    b = np.asarray(per_event_b, dtype=float)
    _check_same_len(a, b)
    diff = b - a
    out = bootstrap_ci(diff, n_boot=n_boot, level=level, seed=seed)
    out["significant"] = bool(out["low"] is not None and (out["low"] > 0 or out["high"] < 0))
    out["better"] = "B" if out["estimate"] is not None and out["estimate"] < 0 else "A"
    return out


# ----------------------------------------------------- split temporali sicuri

def temporal_split(
    timestamps: Sequence[str],
    train_end: str,
    test_start: str,
) -> tuple[np.ndarray, np.ndarray]:
    """Indici di train e test con controllo anti-leakage.

    Richiede che train_end <= test_start e restituisce indici di eventi
    con timestamp <= train_end (train) e >= test_start (test).
    Solleva ValueError se la finestra si sovrappone o se un gruppo e' vuoto.
    """
    ts = np.asarray(timestamps, dtype="datetime64[s]")
    tr_end = np.datetime64(train_end, "s")
    te_start = np.datetime64(test_start, "s")
    if tr_end > te_start:
        raise ValueError("leakage: train_end successivo a test_start")
    train = np.where(ts <= tr_end)[0]
    test = np.where(ts >= te_start)[0]
    overlap = set(train.tolist()) & set(test.tolist())
    if overlap:
        raise ValueError(f"leakage: {len(overlap)} eventi presenti in train e test")
    if train.size == 0 or test.size == 0:
        raise ValueError("split vuoto: train o test senza eventi")
    return train, test


def walk_forward_splits(
    timestamps: Sequence[str],
    n_folds: int = 4,
    min_train_fraction: float = 0.5,
) -> list[tuple[np.ndarray, np.ndarray]]:
    """Split walk-forward in ordine temporale, senza mescolare passato e futuro."""
    ts = np.asarray(timestamps, dtype="datetime64[s]")
    order = np.argsort(ts)
    n = ts.size
    start = int(n * min_train_fraction)
    if n_folds < 1 or start >= n - 1:
        raise ValueError("dati insufficienti per il numero di fold richiesto")
    test_size = max(1, (n - start) // n_folds)
    folds = []
    for k in range(n_folds):
        train_idx = order[: start + k * test_size]
        test_idx = order[start + k * test_size : start + (k + 1) * test_size]
        if test_idx.size == 0:
            break
        if ts[train_idx].max() >= ts[test_idx].min():
            raise ValueError("leakage: train non interamente precedente al test")
        folds.append((train_idx, test_idx))
    return folds


# ------------------------------------------------------- report per gruppo

@dataclass
class MetricResult:
    value: float | None
    n: int
    status: str
    details: dict = field(default_factory=dict)


def guarded(metric: Callable[..., float], n: int, min_sample: int = MIN_SAMPLE_DEFAULT, **kwargs) -> MetricResult:
    """Esegue la metrica solo sopra la soglia minima, altrimenti stato UNKNOWN."""
    if n < min_sample:
        return MetricResult(value=None, n=n, status="UNKNOWN", details={"min_sample": min_sample})
    return MetricResult(value=float(metric(**kwargs)), n=n, status="VERIFIED", details={})


def grouped_brier(
    probs: Sequence[Sequence[float]],
    y: Sequence[int],
    groups: Iterable[str],
    min_sample: int = MIN_SAMPLE_DEFAULT,
) -> dict[str, MetricResult]:
    """Brier multiclasse per gruppo (mercato, competizione, periodo)."""
    P = np.asarray(probs, dtype=float)
    y_arr = np.asarray(y, dtype=int)
    g = np.asarray(list(groups), dtype=object)
    _check_probs_matrix(P, y_arr)
    if g.size != y_arr.size:
        raise ValueError("gruppi e outcome hanno lunghezze diverse")
    out: dict[str, MetricResult] = {}
    for name in sorted(set(g.tolist())):
        mask = g == name
        n = int(mask.sum())
        out[str(name)] = guarded(
            brier_multiclass,
            n,
            min_sample=min_sample,
            probs=P[mask],
            y=y_arr[mask],
        )
    return out


# --------------------------------------------------------------- validazioni

def _check_same_len(a: np.ndarray, b: np.ndarray) -> None:
    if len(a) != len(b):
        raise ValueError("lunghezze diverse tra previsioni e outcome")


def _check_range(a: np.ndarray, lo: float, hi: float) -> None:
    if a.size and (a.min() < lo or a.max() > hi):
        raise ValueError(f"valori fuori intervallo [{lo}, {hi}]")


def _check_binary(y: np.ndarray) -> None:
    if y.size and not np.isin(y, [0.0, 1.0]).all():
        raise ValueError("outcome binari devono essere 0 o 1")


def _check_probs_matrix(P: np.ndarray, y: np.ndarray) -> None:
    if P.ndim != 2:
        raise ValueError("le probabilita' devono essere una matrice eventi x classi")
    if P.shape[0] != y.size:
        raise ValueError("numero di righe diverso dal numero di outcome")
    _check_range(P, 0.0, 1.0)
    if not np.allclose(P.sum(axis=1), 1.0, atol=1e-6):
        raise ValueError("le probabilita' per evento devono sommare 1")
    if y.size and (y.min() < 0 or y.max() >= P.shape[1]):
        raise ValueError("outcome fuori dall'indice delle classi")


# --------------------------------- bootstrap a blocchi per eventi dipendenti

def block_bootstrap_ci(
    values: Sequence[float],
    block_size: int | None = None,
    statistic: Callable[[np.ndarray], float] = np.mean,
    n_boot: int = 2000,
    level: float = 0.95,
    seed: int = 20260101,
) -> dict:
    """Bootstrap a blocchi mobili per serie ordinate con dipendenza seriale.

    A differenza del bootstrap percentile semplice, ricampiona blocchi contigui:
    preserva l'ordine e la correlazione tra eventi vicini (stessa giornata,
    stessa competizione, stessa finestra temporale).
    """
    v = np.asarray(values, dtype=float)
    n = v.size
    if n == 0:
        return {"estimate": None, "low": None, "high": None, "n": 0, "seed": seed,
                "block_size": block_size, "method": "moving_block"}
    if block_size is None:
        block_size = max(2, int(round(np.sqrt(n))))
    if block_size < 1:
        raise ValueError("block_size deve essere almeno 1")
    if block_size > n:
        block_size = n
    n_blocks = int(np.ceil(n / block_size))
    rng = np.random.default_rng(seed)
    stats = np.empty(n_boot)
    for i in range(n_boot):
        starts = rng.integers(0, n - block_size + 1, size=n_blocks)
        sample = np.concatenate([v[s:s + block_size] for s in starts])[:n]
        stats[i] = statistic(sample)
    alpha = (1.0 - level) / 2.0
    return {
        "estimate": float(statistic(v)),
        "low": float(np.quantile(stats, alpha)),
        "high": float(np.quantile(stats, 1.0 - alpha)),
        "n": int(n),
        "seed": seed,
        "level": level,
        "n_boot": n_boot,
        "block_size": int(block_size),
        "method": "moving_block",
    }


def paired_block_difference_ci(
    per_event_a: Sequence[float],
    per_event_b: Sequence[float],
    block_size: int | None = None,
    n_boot: int = 2000,
    level: float = 0.95,
    seed: int = 20260101,
) -> dict:
    """Confronto appaiato con bootstrap a blocchi. Differenza = B - A."""
    a = np.asarray(per_event_a, dtype=float)
    b = np.asarray(per_event_b, dtype=float)
    _check_same_len(a, b)
    out = block_bootstrap_ci(b - a, block_size=block_size, n_boot=n_boot, level=level, seed=seed)
    out["significant"] = bool(out["low"] is not None and (out["low"] > 0 or out["high"] < 0))
    out["better"] = "B" if out["estimate"] is not None and out["estimate"] < 0 else "A"
    return out


# ------------------------------------------------ potenza e dimensione campione

def minimum_detectable_effect(
    n: int,
    sigma: float,
    alpha: float = 0.05,
    power: float = 0.8,
) -> float | None:
    """Differenza minima rilevabile su n eventi con deviazione standard sigma.

    Approssimazione normale a due code. Restituisce None se n non e' positivo.
    Serve a dichiarare in anticipo se un confronto puo' concludere qualcosa.
    """
    if n <= 0:
        return None
    if sigma <= 0:
        raise ValueError("sigma deve essere positiva")
    from statistics import NormalDist

    z_alpha = NormalDist().inv_cdf(1.0 - alpha / 2.0)
    z_power = NormalDist().inv_cdf(power)
    return float((z_alpha + z_power) * sigma / np.sqrt(n))


# ----------------------------------------------------- report di validazione

REPORT_FIELDS = ("metric", "value", "low", "high", "n", "seed", "window", "dataset_id", "status")


def validation_report(
    metric: str,
    result: dict,
    dataset_id: str | None = None,
    window: tuple[str, str] | None = None,
    status: str = "UNKNOWN",
) -> dict:
    """Costruisce il report con i campi obbligatori del protocollo.

    Nessun campo viene inventato: se un dato manca resta None e lo stato lo dichiara.
    """
    if metric not in {"brier_multiclass", "brier_binary", "log_loss", "ece", "paired_difference"}:
        raise ValueError(f"metrica non ammessa nel report: {metric}")
    n = result.get("n")
    low = result.get("low", result.get("estimate"))
    high = result.get("high", result.get("estimate"))
    value = result.get("estimate", result.get("value"))
    if n is None:
        computed_status = "UNKNOWN"
    elif n < MIN_SAMPLE_DEFAULT:
        computed_status = "UNKNOWN"
    elif low is None or high is None:
        computed_status = "PARTIAL"
    else:
        computed_status = status if status != "UNKNOWN" else "VERIFIED"
    report = {
        "metric": metric,
        "value": value,
        "low": low,
        "high": high,
        "n": n,
        "seed": result.get("seed"),
        "window": list(window) if window else None,
        "dataset_id": dataset_id,
        "status": computed_status,
        "block_size": result.get("block_size"),
        "significant": result.get("significant"),
    }
    return {k: report[k] for k in REPORT_FIELDS} | {
        "block_size": report["block_size"],
        "significant": report["significant"],
    }


def report_to_json(report: dict) -> str:
    """Serializza il report in JSON ordinato, pronto per il registro delle evidenze."""
    import json

    missing = [f for f in REPORT_FIELDS if f not in report]
    if missing:
        raise ValueError(f"campi obbligatori mancanti: {missing}")
    return json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False)
