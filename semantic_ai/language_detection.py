"""Script-based heuristic. Latin script is assumed English, so Hinglish is misread."""
def detect(text: str) -> dict:
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return {"language": "unknown", "script_share": 0.0}
    hi = sum("\u0900" <= c <= "\u097F" for c in letters) / len(letters)
    en = sum(c.isascii() for c in letters) / len(letters)
    lang, share = max((("hi", hi), ("en", en)), key=lambda x: x[1])
    return {"language": lang if share >= 0.6 else "mixed/unknown", "script_share": round(share, 3)}
