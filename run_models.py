import json, random
from pathlib import Path
import pandas as pd
from survey.schema import validate_survey, ALLOWED
from models.evaluation import evaluate
from database.db_manager import Database

root = Path(__file__).parent
train = validate_survey(pd.read_csv(root / "data/synthetic/synthetic_survey_dataset.csv"))
# Independently drawn synthetic sample, to exercise the external-validation path.
rng = random.Random(99)
ext = pd.DataFrame([{"participant_id": f"EXT{i:04d}",
                     **{c: rng.choice(sorted(v)) for c, v in ALLOWED.items()}} for i in range(300)])
config = {"outcome": "password_manager", "predictors": ["reuse_frequency", "language_cohort"]}
result = evaluate(train, **config, external=validate_survey(ext))
db = Database(root / "data/processed/hppa.db")
with db.connect() as con:
    con.execute("INSERT INTO experiments(name,config_json) VALUES(?,?)",
                ("synthetic-manager-model", json.dumps(config)))
(root / "data/processed/models.json").write_text(json.dumps(
    {"data_label": "SYNTHETIC DEMONSTRATION DATA", **result}, indent=2))
for name, r in result.items():
    print(f"{name}: AUC={r['auc']:.3f} CI=[{r['auc_ci95'][0]:.3f}, {r['auc_ci95'][1]:.3f}] "
          f"acc={r['accuracy']:.3f} baseline={r['majority_baseline']:.3f} "
          f"ECE={r['calibration']['ece']:.3f} {r['warnings']}")
