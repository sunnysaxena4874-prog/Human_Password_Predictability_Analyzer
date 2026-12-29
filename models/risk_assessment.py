"""General guidance, NOT findings from HPPA data. Nothing is stored or logged."""
ADVICE = [
    "Use a different password for every account; a password manager makes this practical.",
    "Turn on multi-factor authentication, preferably passkeys or security keys.",
    "Prefer long, randomly generated passwords or randomly chosen multi-word passphrases.",
    "Use services that screen new passwords against known compromised ones.",
]

def self_check(password: str) -> list:
    """Returns warnings only: never the input, a score or a suggested alternative."""
    notes = []
    if len(password) < 15:
        notes.append("Shorter than 15 characters, the NIST SP 800-63B-4 minimum "
                     "for a password used without a second factor.")
    if len(password) and len(set(password)) <= len(password) // 3:
        notes.append("Uses very few distinct characters.")
    if password.isdigit():
        notes.append("Contains digits only.")
    return notes or ["No basic issue found. This does NOT show the password is safe."]
