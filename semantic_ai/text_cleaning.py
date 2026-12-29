import re, unicodedata

def clean(text: str, max_chars: int = 2000) -> str:
    if not isinstance(text, str):
        raise ValueError("Text must be a string")
    text = re.sub(r"\s+", " ", unicodedata.normalize("NFC", text)).strip()
    if not text:
        raise ValueError("Text is empty")
    if len(text) > max_chars:
        raise ValueError(f"Text exceeds {max_chars} characters")
    return text
