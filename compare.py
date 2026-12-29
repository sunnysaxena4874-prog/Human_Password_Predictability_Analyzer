"""Usage: python compare.py [first_file second_file]"""
import json, random, string, sys
from pathlib import Path
from core.data_loader import load_dataset
from core.schema_validation import validate
from analytics.cohort_comparison import compare

root = Path(__file__).parent
syn = root / "data/synthetic"
if len(sys.argv) == 3:
    paths = sys.argv[1:]
else:
    # Demo set B is deliberately longer, so a length difference should appear.
    b, rng = syn / "synthetic_structural_b.csv", random.Random(7)
    pool = string.ascii_lowercase * 3 + string.digits
    import pandas as pd
    pd.DataFrame({"synthetic_sample": ["".join(rng.choices(pool, k=rng.randint(10, 18)))
                                       for _ in range(1000)],
                  "data_label": "SYNTHETIC DEMONSTRATION DATA"}).to_csv(b, index=False)
    paths = [syn / "synthetic_structural_dataset.csv", b]

samples = []
for p in paths:
    df = load_dataset(p)
    validate(df, ["synthetic_sample"])
    samples.append(df["synthetic_sample"])
rows = compare(*samples)
out = root / "data/processed/comparison.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(rows, indent=2))
for r in rows:
    d = "n/a" if r["cohens_d"] is None else f"{r['cohens_d']:+.2f}"
    print(f"{r['feature']:20} A={r['mean_a']:.3f} B={r['mean_b']:.3f} d={d} p_holm={r['p_holm']:.4f}")
