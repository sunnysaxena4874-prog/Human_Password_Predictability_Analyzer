"""Mutual information in bits. Plug-in MI is biased upward, so judge it by permutation."""
import numpy as np
import pandas as pd
from analytics.entropy import shannon_entropy

def mutual_information(x, y) -> float:
    x, y = list(x), list(y)
    return max(0.0, shannon_entropy(x) + shannon_entropy(y) - shannon_entropy(zip(x, y)))

def conditional_mi(x, y, z) -> float:
    d = pd.DataFrame({"x": list(x), "y": list(y), "z": list(z)})
    return float(sum(len(g) / len(d) * mutual_information(g.x, g.y) for _, g in d.groupby("z")))

def mi_test(x, y, z=None, n_perm=1000, seed=42) -> dict:
    """Permutes x (within strata of z when given)."""
    d = pd.DataFrame({"x": list(x), "y": list(y), "z": 0 if z is None else list(z)}).dropna()
    rng = np.random.default_rng(seed)
    stat = lambda xs: conditional_mi(xs, d.y, d.z)
    observed = stat(d.x.to_numpy())
    groups = list(d.groupby("z").indices.values())
    hits, xp = 0, d.x.to_numpy().copy()
    for _ in range(n_perm):
        for idx in groups:
            xp[idx] = rng.permutation(xp[idx])
        hits += stat(xp) >= observed - 1e-12
    return {"n": len(d), "mi_bits": observed, "p": (hits + 1) / (n_perm + 1)}
