import json
from pathlib import Path
import pandas as pd
from survey.schema import validate_survey
from survey.analysis import summarise
from analytics.association import mi_test
from analytics.statistical_tests import holm
from models.regression import logistic

root = Path(__file__).parent
df = validate_survey(pd.read_csv(root / "data/synthetic/synthetic_survey_dataset.csv"))
pairs = [("reuse_frequency", "password_manager"), ("passphrase_preference", "password_manager"),
         ("creation_method", "reuse_frequency")]
tests = [{"x": x, "y": y, "given": "language_cohort",
          **mi_test(df[x], df[y], df["language_cohort"])} for x, y in pairs]
for t, p in zip(tests, holm([t["p"] for t in tests])):
    t["p_holm"] = p
model = logistic(df, "password_manager", ["reuse_frequency", "language_cohort"])
out = root / "data/processed/survey.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({"data_label": "SYNTHETIC DEMONSTRATION DATA",
                           "summary": summarise(df), "tests": tests, "model": model}, indent=2))
for t in tests:
    print(f"{t['x']} vs {t['y']} | cohort: CMI={t['mi_bits']:.4f} p_holm={t['p_holm']:.3f}")
for r in model["terms"]:
    lo, hi = r["ci95"]
    print(f"{r['term']:45} OR={r['odds_ratio']:.2f} [{lo:.2f}, {hi:.2f}] p={r['p']:.3f}")
