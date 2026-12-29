"""Compare two datasets using one value per string (the string is the sampling unit)."""
from analytics.character_stats import char_class
from analytics.statistical_tests import permutation_test, bootstrap_diff_ci, cohens_d, holm

def features(strings, min_group=10) -> dict:
    s = [x for x in strings if isinstance(x, str) and x]
    if len(s) < min_group:
        raise ValueError(f"Need at least {min_group} samples")
    out = {"length": [len(x) for x in s]}
    for cls in ("lower", "upper", "digit", "other"):
        out[f"{cls}_share"] = [sum(char_class(c) == cls for c in x) / len(x) for x in s]
    out["has_adjacent_repeat"] = [float(any(p == q for p, q in zip(x, x[1:]))) for x in s]
    return out

def compare(first, second, seed=42, n_perm=5000) -> list:
    fa, fb = features(first), features(second)
    rows = []
    for name in fa:
        a, b = fa[name], fb[name]
        rows.append({"feature": name, "n_a": len(a), "n_b": len(b),
                     "mean_a": sum(a) / len(a), "mean_b": sum(b) / len(b),
                     "diff_ci95": bootstrap_diff_ci(a, b, seed=seed),
                     "cohens_d": cohens_d(a, b),
                     "p": permutation_test(a, b, n_perm, seed)})
    for row, adj in zip(rows, holm([r["p"] for r in rows])):
        row["p_holm"] = adj
    return rows
