from collections import Counter
import numpy as np
from analytics.entropy import character_entropy, next_char_entropy

def char_class(c: str) -> str:
    if c.islower(): return "lower"
    if c.isupper(): return "upper"
    if c.isdigit(): return "digit"
    return "other"

def bootstrap_ci(values, n_boot=2000, seed=42, level=0.95):
    """Percentile bootstrap interval for the mean."""
    rng = np.random.default_rng(seed)
    v = np.asarray(values, dtype=float)
    means = rng.choice(v, size=(n_boot, len(v))).mean(axis=1)
    tail = (1 - level) / 2
    return [float(q) for q in np.quantile(means, [tail, 1 - tail])]

def proportions(chars) -> dict:
    counts = Counter(map(char_class, chars))
    total = sum(counts.values())
    return {k: counts[k] / total for k in ("lower", "upper", "digit", "other")}

def analyse(strings, min_group=10, seed=42) -> dict:
    """Aggregates only: no input string appears in the output."""
    strings = [str(s) for s in strings if isinstance(s, str) and s]
    if len(strings) < min_group:
        raise ValueError(f"Need at least {min_group} samples")
    lengths = [len(s) for s in strings]
    chars = "".join(strings)
    positions = {}
    for i in range(max(lengths)):
        at_i = [s[i] for s in strings if len(s) > i]
        if len(at_i) >= min_group:  # suppress small groups
            positions[i + 1] = proportions(at_i)
    return {
        "n": len(strings),
        "length": {"mean": float(np.mean(lengths)), "median": float(np.median(lengths)),
                   "std": float(np.std(lengths, ddof=1)), "min": min(lengths),
                   "max": max(lengths), "mean_ci95": bootstrap_ci(lengths, seed=seed)},
        "class_proportions": proportions(chars),
        "character_frequency": {c: k / len(chars) for c, k in Counter(chars).items()
                                if k >= min_group},
        "position_classes": positions,
        "share_with_adjacent_repeat":
            sum(any(a == b for a, b in zip(s, s[1:])) for s in strings) / len(strings),
        "char_entropy_bits": character_entropy(strings),
        "conditional_entropy_bits": next_char_entropy(strings),
    }
