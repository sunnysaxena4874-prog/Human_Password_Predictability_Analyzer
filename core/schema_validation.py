import pandas as pd

def validate(df: pd.DataFrame, required=()) -> dict:
    if df.empty:
        raise ValueError("Dataset is empty")
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    return {
        "rows": len(df), "columns": df.shape[1],
        "missing_values": {c: int(n) for c, n in df.isna().sum().items()},
        "duplicate_rows": int(df.duplicated().sum()),
        "dtypes": {c: str(t) for c, t in df.dtypes.items()},
    }
