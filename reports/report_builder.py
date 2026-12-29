"""Builds report content from real computations. Aggregates only."""
from collections import Counter
from datetime import date
from pathlib import Path
import pandas as pd
from semantic_ai import embeddings, sentiment_themes as senti
from semantic_ai.cross_media_similarity import cluster
from models.regression import logistic
from analytics.character_stats import analyse
from analytics.association import mi_test
from analytics.statistical_tests import holm
from models.evaluation import evaluate
from models.risk_assessment import ADVICE

def semantic_results():
    path = Path(__file__).resolve().parents[1] / "data/synthetic/cultural_metadata.csv"
    texts = list(pd.read_csv(path)["description"].drop_duplicates())
    x, method = embeddings.embed(texts)
    sent = Counter(s["label"] for s in senti.sentiment(texts))
    themes = Counter(t["theme"] for t in senti.themes(texts))
    lines = [f"SYNTHETIC descriptions, n={len(texts)}. Method: {method}.",
             f"Sentiment: {dict(sent)}. Themes: {dict(themes)}.",
             f"Cluster silhouette: {cluster(x)['silhouette']:.3f}."]
    return lines, dict(themes)

def build(structural, survey, provenance: str) -> dict:
    s = analyse(structural["synthetic_sample"])
    m = evaluate(survey, "password_manager",
                 ["reuse_frequency", "language_cohort"])["cross_validation"]
    pairs = [("reuse_frequency", "password_manager"),
             ("passphrase_preference", "password_manager"),
             ("creation_method", "reuse_frequency")]
    tests = [mi_test(survey[x], survey[y], survey["language_cohort"]) for x, y in pairs]
    adj = holm([t["p"] for t in tests])
    lo, hi = s["length"]["mean_ci95"]
    terms = logistic(survey, "password_manager", ["reuse_frequency", "language_cohort"])["terms"]
    semantic, themes = semantic_results()
    lengths = structural["synthetic_sample"].dropna().str.len().value_counts().sort_index()
    sections = {
        "Dataset metadata and provenance": [provenance,
            f"Structural samples: {len(structural)}. Survey responses: {len(survey)}."],
        "Methodology": ["Plug-in entropy, percentile bootstrap intervals, permutation tests "
                        "of conditional mutual information with Holm correction, and "
                        "5-fold cross-validated logistic regression."],
        "Structural results": [
            f"Mean length {s['length']['mean']:.2f} (95% CI {lo:.2f} to {hi:.2f}).",
            f"Entropy {s['char_entropy_bits']:.3f} bits per character, conditional "
            f"{s['conditional_entropy_bits']:.3f}. Not whole-password entropy."],
        "Semantic results": semantic,
        "Statistical association (controlling for language cohort)": [
            f"{x} and {y}: n={t['n']}, {t['mi_bits']:.4f} bits, adjusted p={p:.3f}."
            for (x, y), t, p in zip(pairs, tests, adj)],
        "Odds ratios for password manager use (95% CI, uncorrected)": [
            f"{t['term']}: {t['odds_ratio']:.2f} ({t['ci95'][0]:.2f} to {t['ci95'][1]:.2f})"
            for t in terms[1:]],
        "Model evaluation": [
            f"AUC {m['auc']:.3f} (95% CI {m['auc_ci95'][0]:.3f} to {m['auc_ci95'][1]:.3f}), "
            f"accuracy {m['accuracy']:.3f}, baseline {m['majority_baseline']:.3f}, "
            f"calibration error {m['calibration']['ece']:.3f}.", *m["warnings"]],
        "Limitations": ["Association is not causation. Only language cohort is controlled. "
                        "No external validation in this report."],
        "Defensive recommendations (general guidance, not study findings)": ADVICE,
    }
    return {"title": "HPPA research report", "date": str(date.today()),
            "sections": sections, "charts": {
                "Character classes (%)": {k: v * 100 for k, v in s["class_proportions"].items()},
                "Length distribution (count)": {str(k): int(v) for k, v in lengths.items() if v >= 10},
                "Themes (texts)": themes}}
