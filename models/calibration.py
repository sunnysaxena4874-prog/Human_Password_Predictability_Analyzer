import numpy as np

def reliability(y, p, bins=5) -> dict:
    """Equal-width bins; ECE is the size-weighted gap between predicted and observed."""
    y, p = np.asarray(y, float), np.asarray(p, float)
    idx = np.minimum((p * bins).astype(int), bins - 1)
    table = [{"n": int(m.sum()), "predicted": float(p[m].mean()), "observed": float(y[m].mean())}
             for m in (idx == b for b in range(bins)) if m.any()]
    ece = sum(r["n"] * abs(r["predicted"] - r["observed"]) for r in table) / len(y)
    return {"bins": table, "ece": float(ece), "brier": float(np.mean((p - y) ** 2))}
