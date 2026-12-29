"""Plug-in (maximum likelihood) estimates in bits. Biased low for small samples."""
from collections import Counter
import math

def shannon_entropy(items) -> float:
    counts = Counter(items)
    n = sum(counts.values())
    if n == 0:
        raise ValueError("No observations")
    return sum((c / n) * math.log2(n / c) for c in counts.values())

def conditional_entropy(pairs) -> float:
    """H(X|Y) from (x, y) pairs, via H(X,Y) - H(Y)."""
    pairs = list(pairs)
    return shannon_entropy(pairs) - shannon_entropy([y for _, y in pairs])

def character_entropy(strings) -> float:
    """Per-character entropy, NOT the entropy of a whole password."""
    return shannon_entropy([ch for s in strings for ch in s])

def next_char_entropy(strings) -> float:
    """H(current | previous), pooled over adjacent characters within each string."""
    return conditional_entropy([(b, a) for s in strings for a, b in zip(s, s[1:])])
