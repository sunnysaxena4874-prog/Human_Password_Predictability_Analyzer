from pathlib import Path
import pandas as pd
from core.privacy_controls import check_frame

READERS = {".csv": pd.read_csv, ".json": pd.read_json, ".parquet": pd.read_parquet}

def load_dataset(path, max_mb: float = 20) -> pd.DataFrame:
    path = Path(path)
    reader = READERS.get(path.suffix.lower())
    if reader is None:
        raise ValueError("Only CSV, JSON and Parquet are supported")
    if path.stat().st_size > max_mb * 1024 * 1024:
        raise ValueError(f"File exceeds {max_mb} MB")
    try:
        df = reader(path)
    except Exception as exc:
        # Type only: parser messages can quote file contents.
        raise ValueError(f"Malformed file ({type(exc).__name__})") from None
    check_frame(df)
    return df
