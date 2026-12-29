import pandas as pd
from survey.schema import ALLOWED

def summarise(df: pd.DataFrame, min_group=10) -> dict:
    """Counts below min_group are suppressed (None)."""
    hide = lambda n: int(n) if n >= min_group or n == 0 else None
    return {c: {"missing_pct": round(float(df[c].isna().mean() * 100), 2),
                "counts": {k: hide(n) for k, n in df[c].value_counts().items()}}
            for c in ALLOWED}
