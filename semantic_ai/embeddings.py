import warnings
from functools import lru_cache
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

@lru_cache(maxsize=2)
def _load(download: bool):
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(MODEL, local_files_only=not download)

def embed(texts, download=False):
    """Return (normalised matrix, method). TF-IDF is a labelled word-overlap fallback."""
    try:
        m = _load(download)
        return np.asarray(m.encode(list(texts), normalize_embeddings=True)), MODEL
    except (ImportError, OSError) as exc:
        warnings.warn(f"Embedding model unavailable ({type(exc).__name__}); using TF-IDF, "
                      "which matches words, not meaning.")
        x = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)).fit_transform(texts)
        return x.toarray(), "tfidf-fallback (not semantic)"
