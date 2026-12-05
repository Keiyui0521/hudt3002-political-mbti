"""Pure-NumPy / Python statistical primitives for HUDT3002 Assessment 3.

Zero dependency on scipy, matplotlib, or statsmodels.
"""

from __future__ import annotations

import math
from typing import Callable, Iterable, Sequence

import numpy as np


def _average_ranks(abs_vals: np.ndarray) -> np.ndarray:
    """Assign 1-based average ranks to sorted/unsorted values (handles ties)."""
    n = len(abs_vals)
    order = np.argsort(abs_vals, kind="mergesort")
    sorted_vals = abs_vals[order]
    ranks_sorted = np.empty(n, dtype=float)
    i = 0
    while i < n:
        j = i + 1
        while j < n and abs(sorted_vals[j] - sorted_vals[i]) <= 1e-12:
            j += 1
        avg_rank = 0.5 * ((i + 1) + j)
        ranks_sorted[i:j] = avg_rank
        i = j
    ranks = np.empty(n, dtype=float)
    ranks[order] = ranks_sorted
    return ranks


def wilcoxon_signed_rank(
    x: Sequence[float] | np.ndarray,
    y: Sequence[float] | np.ndarray | None = None,
    n_mc: int = 20000,
    seed: int = 42,
) -> dict[str, float | int | str]:
    """Two-sided Wilcoxon signed-rank test + matched-pairs rank-biserial r.

    Drops exact zero differences. Uses exact enumeration over all 2^n sign
    assignments when n <= 15, and vectorized Monte-Carlo sign permutations
    when n > 15.
    """
    arr_x = np.asarray(x, dtype=float)
    if y is not None:
        arr_y = np.asarray(y, dtype=float)
        if arr_x.shape != arr_y.shape:
            raise ValueError(f"Paired arrays must have identical shape: {arr_x.shape} vs {arr_y.shape}")
        diff = arr_x - arr_y
    else:
        diff = arr_x.copy()

    mask_valid = np.isfinite(diff)
    diff = diff[mask_valid]
    nonzero = diff[np.abs(diff) > 1e-12]
    n = len(nonzero)
    if n == 0:
        return {
            "n_total": int(len(diff)),
            "n_nonzero": 0,
            "w_plus": 0.0,
            "w_minus": 0.0,
            "w_stat": 0.0,
            "p_value": 1.0,
            "rank_biserial": 0.0,
            "method": "degenerate_all_zero",
        }

    ranks = _average_ranks(np.abs(nonzero))
    total_rank = float(np.sum(ranks))
    w_plus = float(np.sum(ranks[nonzero > 0]))
    w_minus = float(np.sum(ranks[nonzero < 0]))
    w_stat = min(w_plus, w_minus)
    rank_biserial = float((w_plus - w_minus) / total_rank) if total_rank > 0 else 0.0

    if n <= 15:
        # Exact enumeration of all 2^n sign flips
        ints = np.arange(1 << n, dtype=np.uint32)[:, None]
        bits = (ints >> np.arange(n, dtype=np.uint32)) & 1
        w_plus_dist = bits @ ranks
        w_dist = np.minimum(w_plus_dist, total_rank - w_plus_dist)
        p_val = float(np.mean(w_dist <= w_stat + 1e-12))
        method = "exact"
    else:
        rng = np.random.default_rng(seed)
        # Process in chunks to keep memory tiny
        chunk = 5000
        extreme = 0
        done = 0
        while done < n_mc:
            m = min(chunk, n_mc - done)
            bits = rng.integers(0, 2, size=(m, n), dtype=np.int8)
            w_plus_dist = bits @ ranks
            w_dist = np.minimum(w_plus_dist, total_rank - w_plus_dist)
            extreme += int(np.sum(w_dist <= w_stat + 1e-12))
            done += m
        p_val = float((extreme + 1) / (n_mc + 1))
        method = f"monte_carlo_{n_mc}"

    return {
        "n_total": int(len(diff)),
        "n_nonzero": int(n),
        "w_plus": round(w_plus, 4),
        "w_minus": round(w_minus, 4),
        "w_stat": round(w_stat, 4),
        "p_value": float(min(1.0, max(0.0, p_val))),
        "rank_biserial": round(rank_biserial, 4),
        "method": method,
    }


def cliffs_delta(
    x: Sequence[float] | np.ndarray,
    y: Sequence[float] | np.ndarray,
) -> float:
    """Compute Cliff's delta dominance statistic in [-1, +1]."""
    ax = np.asarray(x, dtype=float)
    ay = np.asarray(y, dtype=float)
    ax = ax[np.isfinite(ax)]
    ay = ay[np.isfinite(ay)]
    if len(ax) == 0 or len(ay) == 0:
        return 0.0
    diff = ax[:, None] - ay[None, :]
    n_gt = int(np.sum(diff > 1e-12))
    n_lt = int(np.sum(diff < -1e-12))
    return float((n_gt - n_lt) / (len(ax) * len(ay)))


def bootstrap_ci(
    values: Sequence[float] | np.ndarray,
    stat_fn: Callable[[np.ndarray], float] = np.mean,
    n_boot: int = 10000,
    alpha: float = 0.05,
    seed: int = 42,
    strata: Sequence[str] | None = None,
) -> dict[str, float | int | None]:
    """Item-level (optionally stratified) bootstrap 95% percentile CI."""
    arr = np.asarray(values, dtype=float)
    if strata is not None:
        if len(strata) != len(arr):
            raise ValueError("strata length must match values length")
        valid_mask = np.isfinite(arr)
        arr = arr[valid_mask]
        strata_arr = np.asarray(strata)[valid_mask]
    else:
        arr = arr[np.isfinite(arr)]
        strata_arr = None

    n = len(arr)
    if n == 0:
        return {"estimate": None, "ci_low": None, "ci_high": None, "se": None, "n": 0}

    point = float(stat_fn(arr))
    if n == 1:
        return {"estimate": point, "ci_low": point, "ci_high": point, "se": 0.0, "n": 1}

    rng = np.random.default_rng(seed)
    if strata_arr is None:
        if stat_fn is np.mean:
            idx = rng.integers(0, n, size=(n_boot, n))
            boots = np.mean(arr[idx], axis=1)
        elif stat_fn is np.median:
            idx = rng.integers(0, n, size=(n_boot, n))
            boots = np.median(arr[idx], axis=1)
        else:
            idx = rng.integers(0, n, size=(n_boot, n))
            boots = np.array([stat_fn(arr[row]) for row in idx], dtype=float)
    else:
        # Stratified item-level resampling within each stratum
        unique_strata = list(dict.fromkeys(strata_arr.tolist()))
        stratum_vals = [arr[strata_arr == s] for s in unique_strata]
        if stat_fn is np.mean:
            parts = []
            for sv in stratum_vals:
                m = len(sv)
                idx = rng.integers(0, m, size=(n_boot, m))
                parts.append(sv[idx])
            combined = np.hstack(parts)
            boots = np.mean(combined, axis=1)
        else:
            parts = []
            for sv in stratum_vals:
                m = len(sv)
                idx = rng.integers(0, m, size=(n_boot, m))
                parts.append(sv[idx])
            combined = np.hstack(parts)
            boots = np.array([stat_fn(row) for row in combined], dtype=float)

    lo = float(np.quantile(boots, alpha / 2.0))
    hi = float(np.quantile(boots, 1.0 - alpha / 2.0))
    se = float(np.std(boots, ddof=1))
    return {
        "estimate": round(point, 4),
        "ci_low": round(lo, 4),
        "ci_high": round(hi, 4),
        "se": round(se, 4),
        "n": int(n),
    }


def holm_bonferroni(p_values: Sequence[float]) -> list[float]:
    """Holm-Bonferroni step-down adjusted p-values preserving original order."""
    m = len(p_values)
    if m == 0:
        return []
    indexed = sorted(enumerate(p_values), key=lambda kv: kv[1])
    adjusted_sorted = [0.0] * m
    running_max = 0.0
    for rank, (_, p) in enumerate(indexed):
        adj = min(1.0, (m - rank) * float(p))
        running_max = max(running_max, adj)
        adjusted_sorted[rank] = running_max
    out = [0.0] * m
    for rank, (orig_idx, _) in enumerate(indexed):
        out[orig_idx] = round(adjusted_sorted[rank], 8)
    return out


def benjamini_hochberg(p_values: Sequence[float]) -> list[float]:
    """Benjamini-Hochberg step-up FDR q-values preserving original order."""
    m = len(p_values)
    if m == 0:
        return []
    indexed = sorted(enumerate(p_values), key=lambda kv: kv[1])
    q_sorted = [0.0] * m
    running_min = 1.0
    for rank in range(m - 1, -1, -1):
        _, p = indexed[rank]
        q = min(1.0, (m / (rank + 1)) * float(p))
        running_min = min(running_min, q)
        q_sorted[rank] = running_min
    out = [0.0] * m
    for rank, (orig_idx, _) in enumerate(indexed):
        out[orig_idx] = round(q_sorted[rank], 8)
    return out


def cronbach_alpha(matrix: np.ndarray) -> dict[str, float | int | None]:
    """Compute Cronbach's alpha for (n_subjects, k_items) matrix.

    Missing values (NaN) are column-mean-imputed after filtering subjects with
    fewer than 2 valid items; zero-variance total scores yield alpha=None.
    """
    arr = np.asarray(matrix, dtype=float)
    if arr.ndim != 2 or arr.shape[0] < 2 or arr.shape[1] < 2:
        return {"alpha": None, "n_subjects": int(arr.shape[0]) if arr.ndim == 2 else 0, "k_items": int(arr.shape[1]) if arr.ndim == 2 else 0}

    valid_rows = np.sum(np.isfinite(arr), axis=1) >= 2
    arr = arr[valid_rows]
    valid_cols = np.sum(np.isfinite(arr), axis=0) >= 2
    arr = arr[:, valid_cols]
    n_subj, k = arr.shape
    if n_subj < 2 or k < 2:
        return {"alpha": None, "n_subjects": int(n_subj), "k_items": int(k)}

    # Impute any remaining isolated NaNs with item mean
    col_means = np.nanmean(arr, axis=0)
    nan_mask = ~np.isfinite(arr)
    if np.any(nan_mask):
        arr = arr.copy()
        rows_idx, cols_idx = np.where(nan_mask)
        arr[rows_idx, cols_idx] = col_means[cols_idx]

    item_vars = np.var(arr, axis=0, ddof=1)
    total_scores = np.sum(arr, axis=1)
    total_var = float(np.var(total_scores, ddof=1))
    if total_var <= 1e-12:
        return {"alpha": None, "n_subjects": int(n_subj), "k_items": int(k)}

    alpha = (k / (k - 1.0)) * (1.0 - float(np.sum(item_vars)) / total_var)
    return {
        "alpha": round(float(alpha), 4),
        "n_subjects": int(n_subj),
        "k_items": int(k),
    }


def item_pca_svd(
    matrix: np.ndarray,
    n_components: int = 2,
    standardize: bool = False,
) -> dict:
    """Compute item-level PCA via np.linalg.svd on (n_samples, n_features)."""
    arr = np.asarray(matrix, dtype=float)
    if arr.ndim != 2 or arr.shape[0] < 2 or arr.shape[1] < 1:
        return {"variance_explained": [], "scores": [], "loadings": [], "n_samples": 0, "n_features": 0}

    # Impute NaNs with column means (0 if all-NaN)
    arr = arr.copy()
    for j in range(arr.shape[1]):
        col = arr[:, j]
        fin = np.isfinite(col)
        if not np.all(fin):
            fill = float(np.mean(col[fin])) if np.any(fin) else 0.0
            col[~fin] = fill

    centered = arr - np.mean(arr, axis=0, keepdims=True)
    if standardize:
        stds = np.std(centered, axis=0, ddof=1)
        stds = np.where(stds > 1e-12, stds, 1.0)
        centered = centered / stds

    u, s, vt = np.linalg.svd(centered, full_matrices=False)
    total_energy = float(np.sum(s ** 2))
    var_ratio = [
        round(float((sv ** 2) / total_energy), 6) if total_energy > 1e-12 else 0.0
        for sv in s
    ]
    k = min(n_components, u.shape[1])
    scores = (u[:, :k] * s[:k]).tolist()
    loadings = vt[:k, :].tolist()
    return {
        "n_samples": int(arr.shape[0]),
        "n_features": int(arr.shape[1]),
        "singular_values": [round(float(v), 4) for v in s[: max(k, 5)]],
        "variance_explained": var_ratio,
        "scores": scores,
        "loadings": loadings,
    }


def silhouette_width(vectors: np.ndarray, labels: Sequence[int | str]) -> dict:
    """Compute mean and per-sample Euclidean silhouette width in [-1, +1]."""
    arr = np.asarray(vectors, dtype=float)
    n = len(arr)
    if n < 3 or len(labels) != n:
        return {"mean_silhouette": None, "n_samples": int(n), "n_clusters": len(set(labels))}

    unique_labels = list(dict.fromkeys(labels))
    if len(unique_labels) < 2 or len(unique_labels) >= n:
        return {"mean_silhouette": None, "n_samples": int(n), "n_clusters": len(unique_labels)}

    diff = arr[:, None, :] - arr[None, :, :]
    dist = np.sqrt(np.sum(diff ** 2, axis=-1))

    label_arr = np.asarray(labels)
    sil_vals = np.zeros(n, dtype=float)
    for i in range(n):
        same = label_arr == label_arr[i]
        same_count = int(np.sum(same))
        if same_count <= 1:
            sil_vals[i] = 0.0
            continue
        a_i = float(np.sum(dist[i, same]) / (same_count - 1))
        b_i = math.inf
        for lbl in unique_labels:
            if lbl == label_arr[i]:
                continue
            other = label_arr == lbl
            b_i = min(b_i, float(np.mean(dist[i, other])))
        denom = max(a_i, b_i)
        sil_vals[i] = (b_i - a_i) / denom if denom > 1e-12 else 0.0

    per_cluster = {}
    for lbl in unique_labels:
        mask = label_arr == lbl
        per_cluster[str(lbl)] = round(float(np.mean(sil_vals[mask])), 4)

    return {
        "mean_silhouette": round(float(np.mean(sil_vals)), 4),
        "per_cluster": per_cluster,
        "n_samples": int(n),
        "n_clusters": len(unique_labels),
    }


def kmeans_cluster(vectors: np.ndarray, k: int, max_iter: int = 50, seed: int = 42) -> list[int]:
    """Deterministic pure-NumPy k-means clustering for silhouette evaluation."""
    arr = np.asarray(vectors, dtype=float)
    n = len(arr)
    if k <= 1 or n <= k:
        return list(range(n))

    rng = np.random.default_rng(seed)
    # k-means++ initialization
    centers = [arr[int(rng.integers(0, n))]]
    for _ in range(1, k):
        d2 = np.min(
            np.stack([np.sum((arr - c) ** 2, axis=1) for c in centers], axis=1),
            axis=1,
        )
        total = float(np.sum(d2))
        if total <= 1e-12:
            idx = int(rng.integers(0, n))
        else:
            probs = d2 / total
            idx = int(rng.choice(n, p=probs))
        centers.append(arr[idx])
    centroids = np.stack(centers, axis=0)

    labels = np.zeros(n, dtype=int)
    for _ in range(max_iter):
        dists = np.sum((arr[:, None, :] - centroids[None, :, :]) ** 2, axis=-1)
        new_labels = np.argmin(dists, axis=1)
        if np.array_equal(new_labels, labels):
            break
        labels = new_labels
        for j in range(k):
            mask = labels == j
            if np.any(mask):
                centroids[j] = np.mean(arr[mask], axis=0)
    return labels.tolist()


def cohens_kappa(
    labels_a: Sequence[str],
    labels_b: Sequence[str],
    categories: Sequence[str] | None = None,
) -> dict:
    """Compute unweighted Cohen's kappa + standard error & 95% CI."""
    if len(labels_a) != len(labels_b):
        raise ValueError("Coder label sequences must have equal length.")
    n = len(labels_a)
    if n == 0:
        return {"kappa": None, "p_observed": None, "p_expected": None, "se": None, "ci_low": None, "ci_high": None, "n": 0}

    cats = list(categories) if categories is not None else sorted(set(labels_a) | set(labels_b))
    cat_idx = {c: i for i, c in enumerate(cats)}
    k = len(cats)
    cm = np.zeros((k, k), dtype=float)
    for a, b in zip(labels_a, labels_b):
        if a in cat_idx and b in cat_idx:
            cm[cat_idx[a], cat_idx[b]] += 1.0

    total = float(np.sum(cm))
    if total == 0:
        return {"kappa": None, "p_observed": None, "p_expected": None, "se": None, "ci_low": None, "ci_high": None, "n": 0}

    p_obs = float(np.trace(cm) / total)
    row_marginals = np.sum(cm, axis=1) / total
    col_marginals = np.sum(cm, axis=0) / total
    p_exp = float(np.sum(row_marginals * col_marginals))

    if abs(1.0 - p_exp) <= 1e-12:
        kappa = 1.0 if abs(p_obs - 1.0) <= 1e-12 else 0.0
        se = 0.0
    else:
        kappa = (p_obs - p_exp) / (1.0 - p_exp)
        # Fleiss standard error for Cohen's kappa
        se = math.sqrt(max(0.0, (p_obs * (1.0 - p_obs)) / (total * ((1.0 - p_exp) ** 2))))

    return {
        "kappa": round(float(kappa), 4),
        "p_observed": round(p_obs, 4),
        "p_expected": round(p_exp, 4),
        "se": round(se, 4),
        "ci_low": round(float(kappa - 1.96 * se), 4),
        "ci_high": round(float(kappa + 1.96 * se), 4),
        "n": int(total),
        "categories": cats,
        "confusion_matrix": cm.astype(int).tolist(),
    }


def classification_metrics(
    y_true: Sequence[str],
    y_pred: Sequence[str],
    categories: Sequence[str] | None = None,
) -> dict:
    """Compute accuracy, macro-F1, per-class P/R/F1, and confusion matrix."""
    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must have equal length.")
    cats = list(categories) if categories is not None else sorted(set(y_true) | set(y_pred))
    cat_idx = {c: i for i, c in enumerate(cats)}
    k = len(cats)
    cm = np.zeros((k, k), dtype=int)
    for t, p in zip(y_true, y_pred):
        if t in cat_idx and p in cat_idx:
            cm[cat_idx[t], cat_idx[p]] += 1

    total = int(np.sum(cm))
    acc = float(np.trace(cm) / total) if total > 0 else 0.0
    per_class = {}
    f1s = []
    for i, c in enumerate(cats):
        tp = int(cm[i, i])
        fp = int(np.sum(cm[:, i]) - tp)
        fn = int(np.sum(cm[i, :]) - tp)
        support = int(np.sum(cm[i, :]))
        prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0
        per_class[c] = {
            "precision": round(prec, 4),
            "recall": round(rec, 4),
            "f1": round(f1, 4),
            "support": support,
        }
        if support > 0:
            f1s.append(f1)

    macro_f1 = float(np.mean(f1s)) if f1s else 0.0
    return {
        "n": total,
        "accuracy": round(acc, 4),
        "macro_f1": round(macro_f1, 4),
        "categories": cats,
        "per_class": per_class,
        "confusion_matrix": cm.tolist(),
    }
