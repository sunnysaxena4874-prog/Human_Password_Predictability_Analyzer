"""Reject credential dumps and personal identifiers. Errors never echo cell values."""
import re
import pandas as pd

BANNED = {"password", "passwd", "pwd", "pass", "hash", "username", "user", "login",
          "email", "name", "fullname", "phone", "mobile", "address", "dob", "ip"}
SAFE = {"password_manager"}  # yes/no survey answer, not a credential
EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[A-Za-z]{2,}")
HEXHASH = re.compile(r"^(?:[a-fA-F0-9]{32}|[a-fA-F0-9]{40}|[a-fA-F0-9]{64})$")

class PrivacyError(ValueError):
    pass

def check_frame(df: pd.DataFrame) -> None:
    for col in df.columns:
        key = str(col).strip().lower()
        if key not in SAFE and (key in BANNED or set(re.split(r"[_\-\s]+", key)) & {"password", "passwd", "email"}):
            raise PrivacyError(f"Prohibited column: {col}")
        values = df[col].dropna().astype(str)
        if values.map(lambda v: bool(EMAIL.search(v) or HEXHASH.match(v))).any():
            raise PrivacyError(f"Column '{col}' contains email-like or hash-like values")
    # Raw strings are only accepted from explicitly labelled synthetic data.
    if "synthetic_sample" in df.columns:
        label = df.get("data_label")
        if label is None or not (label == "SYNTHETIC DEMONSTRATION DATA").all():
            raise PrivacyError("synthetic_sample requires the synthetic label on every row")
