import json, sys
from datetime import date
from pathlib import Path
import yaml
from core.data_loader import load_dataset
from core.schema_validation import validate
from core.provenance import Provenance
from analytics.character_stats import analyse
from database.db_manager import Database

root = Path(__file__).parent
cfg = yaml.safe_load((root / "config/settings.yaml").read_text())
path = sys.argv[1] if len(sys.argv) > 1 else root / "data/synthetic/synthetic_structural_dataset.csv"
df = load_dataset(path, cfg["max_file_mb"])
validate(df, ["synthetic_sample"])
result = analyse(df["synthetic_sample"], cfg["min_group_size"], cfg["random_seed"])
db = Database(root / cfg["db_path"])
prov = Provenance(name=Path(path).name, source="scripts/make_synthetic.py",
                  licence="Project-generated", collected_on=date.today(), data_tier="synthetic")
db.add_analysis(db.add_dataset(prov, len(df)), "structural", result)
out = root / "data/processed/structural_summary.json"
out.write_text(json.dumps({"data_label": "SYNTHETIC DEMONSTRATION DATA", **result}, indent=2))
print(json.dumps({k: result[k] for k in ("n", "length", "class_proportions",
      "char_entropy_bits", "conditional_entropy_bits")}, indent=2))
