import numpy as np

def permutation_test(a, b, n_perm=5000, seed=42) -> float:
    """Two-sided p-value for a difference in means (add-one corrected)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    pooled = np.concatenate([a, b])
    observed = abs(a.mean() - b.mean())
    rng = np.random.default_rng(seed)
    hits = 0
    for _ in range(n_perm):
        p = rng.permutation(pooled)
        hits += abs(p[:len(a)].mean() - p[len(a):].mean()) >= observed - 1e-12
    return float((hits + 1) / (n_perm + 1))

def bootstrap_diff_ci(a, b, n_boot=2000, seed=42, level=0.95):
    a, b = np.asarray(a, float), np.asarray(b, float)
    rng = np.random.default_rng(seed)
    d = (rng.choice(a, (n_boot, len(a))).mean(1) - rng.choice(b, (n_boot, len(b))).mean(1))
    tail = (1 - level) / 2
    return [float(q) for q in np.quantile(d, [tail, 1 - tail])]

def cohens_d(a, b) -> float | None:
    a, b = np.asarray(a, float), np.asarray(b, float)
    var = ((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2)
    return None if var == 0 else float((a.mean() - b.mean()) / np.sqrt(var))

def holm(pvalues) -> list:
    """Holm-Bonferroni adjusted p-values, in the original order."""
    m, running = len(pvalues), 0.0
    out = [0.0] * m
    for rank, i in enumerate(sorted(range(m), key=lambda i: pvalues[i])):
        running = max(running, min(1.0, (m - rank) * pvalues[i]))
        out[i] = running
    return out
