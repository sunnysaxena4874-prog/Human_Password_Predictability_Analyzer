import pandas as pd
from core.privacy_controls import check_frame

ALLOWED = {
    "language_cohort": {"English", "Hindi", "Bilingual"},
    "password_manager": {"yes", "no"},
    "passphrase_preference": {"yes", "no", "unsure"},
    "reuse_frequency": {"never", "sometimes", "often"},
    "creation_method": {"manager_generated", "self_made", "mixed"},
    "memory_strategy": {"manager", "memorise", "written"},
}

def validate_survey(df: pd.DataFrame) -> pd.DataFrame:
    check_frame(df)
    missing = [c for c in ["participant_id", *ALLOWED] if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    if df["participant_id"].isna().any() or df["participant_id"].duplicated().any():
        raise ValueError("participant_id must be present and unique")
    for col, allowed in ALLOWED.items():
        if (~df[col].dropna().isin(allowed)).any():
            raise ValueError(f"Unexpected category in '{col}'")
    return df
