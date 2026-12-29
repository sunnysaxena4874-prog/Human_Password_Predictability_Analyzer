"""Random demonstration data. Associations here are noise, not findings."""
import random
from pathlib import Path
import pandas as pd

LABEL = "SYNTHETIC DEMONSTRATION DATA"
OUT = Path(__file__).resolve().parents[1] / "data" / "synthetic"
rng = random.Random(42)
OUT.mkdir(parents=True, exist_ok=True)

def sample():
    pool = "abcdefghijklmnopqrstuvwxyz" * 3 + "ABCDEFGHIJ" + "0123456789" * 2 + "!@#_"
    return "".join(rng.choice(pool) for _ in range(rng.randint(8, 16)))

def save(rows, name):
    pd.DataFrame([{**r, "data_label": LABEL} for r in rows]).to_csv(OUT / name, index=False)

save([{"synthetic_sample": sample()} for _ in range(1000)], "synthetic_structural_dataset.csv")
save([{"participant_id": f"SYN{i:04d}",
       "language_cohort": rng.choice(["English", "Hindi", "Bilingual"]),
       "password_manager": rng.choice(["yes", "no"]),
       "passphrase_preference": rng.choice(["yes", "no", "unsure"]),
       "reuse_frequency": rng.choice(["never", "sometimes", "often"]),
       "creation_method": rng.choice(["manager_generated", "self_made", "mixed"]),
       "memory_strategy": rng.choice(["manager", "memorise", "written"])}
      for i in range(500)], "synthetic_survey_dataset.csv")
themes = {"nostalgia": "a return to a childhood home", "adventure": "a journey across unknown land",
          "hope": "a fresh start after hard times", "nature": "rivers, forests and changing seasons",
          "ambition": "a struggle to achieve a great goal", "belonging": "finding a place among friends"}
save([{"item_id": f"C{i:03d}", "media_type": rng.choice(["film", "book", "music"]),
       "theme_hint": t, "description": f"An invented work about {d}."}
      for i, (t, d) in enumerate(list(themes.items()) * 10)], "cultural_metadata.csv")
print("Synthetic datasets written to", OUT)
