from functools import lru_cache
from semantic_ai.embeddings import embed

SENTIMENT_MODEL = "cardiffnlp/twitter-xlm-roberta-base-sentiment"
THEMES = {
    "nostalgia": "memories of childhood, home and the past",
    "adventure": "a journey, exploration and unknown places",
    "ambition": "striving to achieve a great goal",
    "hope": "optimism and a fresh start",
    "belonging": "friendship, family and finding one's place",
    "nature": "rivers, forests, weather and seasons",
    "emotional expression": "strong feelings openly expressed",
}

@lru_cache(maxsize=2)
def _pipe(download: bool):
    from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
    kw = {"local_files_only": not download}
    return pipeline("sentiment-analysis",
                    model=AutoModelForSequenceClassification.from_pretrained(SENTIMENT_MODEL, **kw),
                    tokenizer=AutoTokenizer.from_pretrained(SENTIMENT_MODEL, **kw))

def sentiment(texts, download=False) -> list:
    try:
        out = _pipe(download)(list(texts), truncation=True, max_length=512)
    except (ImportError, OSError):
        return [{"label": "unavailable", "score": None} for _ in texts]
    return [{"label": r["label"].lower(), "score": float(r["score"])} for r in out]

def themes(texts, download=False) -> list:
    """Nearest theme description. Not assigned when only the fallback is available."""
    names = list(THEMES)
    x, method = embed(list(texts) + list(THEMES.values()), download)
    if "fallback" in method:
        return [{"theme": "unavailable", "similarity": None} for _ in texts]
    sims = x[:len(texts)] @ x[len(texts):].T
    return [{"theme": names[r.argmax()], "similarity": float(r.max())} for r in sims]
