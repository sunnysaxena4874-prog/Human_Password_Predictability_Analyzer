"""python run_semantic.py --download  (first run only), then python run_semantic.py"""
import json, sys
from pathlib import Path
import pandas as pd
import sklearn
from semantic_ai import text_cleaning, language_detection, embeddings, sentiment_themes as st
from semantic_ai.cross_media_similarity import cosine_matrix, cluster
from semantic_ai.semantic_validation import agreement
from database.db_manager import Database

root, dl = Path(__file__).parent, "--download" in sys.argv
src = "data/synthetic/cultural_metadata.csv"
df = pd.read_csv(root / src).drop_duplicates("description")
texts = [text_cleaning.clean(t) for t in df["description"]]
x, method = embeddings.embed(texts, dl)
sent, theme = st.sentiment(texts, dl), st.themes(texts, dl)
result = {"data_label": "SYNTHETIC DEMONSTRATION DATA", "source": src,
          "embedding_method": method, "sklearn_version": sklearn.__version__,
          "languages": [language_detection.detect(t) for t in texts],
          "sentiment": sent, "themes": theme,
          "theme_agreement": agreement([t["theme"] for t in theme], list(df["theme_hint"])),
          "similarity": cosine_matrix(x).round(4).tolist(), "clusters": cluster(x)}
out = root / "data/processed/semantic.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result, indent=2), encoding="utf-8")
db = Database(root / "data/processed/hppa.db")
with db.connect() as con:
    for name in (method, st.SENTIMENT_MODEL if sent[0]["score"] is not None else None):
        if name:
            con.execute("INSERT INTO models(name,version,metadata_json) VALUES(?,?,?)",
                        (name, "latest-downloaded", json.dumps({"source": src})))
print("Method:", method)
for t, s, th in zip(texts, sent, theme):
    print(f"{s['label']:11} {th['theme']:20} {t}")
print("Theme agreement:", result["theme_agreement"])
