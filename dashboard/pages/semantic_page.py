from collections import Counter
import pandas as pd
import plotly.express as px
import streamlit as st
from semantic_ai import embeddings, sentiment_themes as senti
from semantic_ai.text_cleaning import clean
from semantic_ai.language_detection import detect
from semantic_ai.cross_media_similarity import cosine_matrix, cluster
from dashboard.components.common import SYN, bar

def semantic():
    st.title("Semantic AI explorer")
    demo = pd.read_csv(SYN / "cultural_metadata.csv")["description"].drop_duplicates()
    up = st.file_uploader("Text file, one description per line", type=["txt"])
    st.caption("Use only public-domain or licensed text.")
    allow = st.checkbox("Allow model download (needed once)")
    if not st.button("Analyse text"):
        return
    try:
        raw = up.getvalue().decode("utf-8").splitlines() if up else demo
        texts = list(dict.fromkeys(clean(t) for t in raw if t.strip()))
        if not 3 <= len(texts) <= 200:
            raise ValueError("Provide between 3 and 200 different lines")
        with st.spinner("Analysing"):
            x, method = embeddings.embed(texts, allow)
            sent, theme = senti.sentiment(texts, allow), senti.themes(texts, allow)
            sims, groups = cosine_matrix(x), cluster(x, min(3, len(texts) - 1))
    except ValueError as exc:
        st.error(str(exc))
        return
    if "fallback" in method:
        st.warning("Models unavailable: similarity and clusters match words, not meaning.")
    st.write(f"Method: {method}")
    bar(dict(Counter(detect(t)["language"] for t in texts)), "Languages", "texts")
    bar(dict(Counter(s["label"] for s in sent)), "Sentiment", "texts")
    bar(dict(Counter(t["theme"] for t in theme)), "Themes", "texts")
    st.plotly_chart(px.imshow(sims, title="Cosine similarity", color_continuous_scale="Blues"))
    px_, py_ = zip(*groups["xy"])
    st.plotly_chart(px.scatter(x=px_, y=py_, color=[str(g) for g in groups["labels"]],
                               hover_name=texts, title="Clusters (PCA view)"))
    st.caption(f"Silhouette score: {groups['silhouette']:.3f}")
