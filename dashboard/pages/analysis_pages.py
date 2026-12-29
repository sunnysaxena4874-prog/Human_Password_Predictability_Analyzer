import pandas as pd
import streamlit as st
from analytics.character_stats import analyse
from analytics.cohort_comparison import compare
from analytics.association import mi_test
from models.regression import logistic
from models.evaluation import evaluate
from survey.schema import validate_survey, ALLOWED
from survey.analysis import summarise
from dashboard.components.common import dataset, bar, log

def structural():
    st.title("Structural analytics")
    df = dataset("structural")
    try:
        r = analyse(df["synthetic_sample"])
    except ValueError as exc:
        st.error(str(exc))
        return
    a, b, c = st.columns(3)
    a.metric("Samples", r["n"])
    b.metric("Mean length", f"{r['length']['mean']:.2f}",
             help="95%% CI %.2f to %.2f" % tuple(r["length"]["mean_ci95"]))
    c.metric("Entropy, bits per character", f"{r['char_entropy_bits']:.2f}",
             help="Not the entropy of a whole password.")
    lengths = df["synthetic_sample"].dropna().str.len().value_counts().sort_index()
    bar({str(k): int(v) for k, v in lengths.items() if v >= 10}, "Length distribution", "count")
    bar(r["class_proportions"], "Character classes")
    st.write(f"Adjacent repeat in {r['share_with_adjacent_repeat']:.1%} of samples. "
             f"Conditional entropy: {r['conditional_entropy_bits']:.2f} bits.")
    if st.button("Save analysis"):
        log("structural", "structural", r["n"], r)
        st.success("Analysis saved")
    other = st.session_state.get("structural")
    if other is not None and st.button("Compare upload with synthetic demo"):
        from dashboard.components.common import SYN
        demo = pd.read_csv(SYN / "synthetic_structural_dataset.csv")["synthetic_sample"]
        with st.spinner("Running permutation tests"):
            st.dataframe(compare(other["synthetic_sample"], demo))

def survey():
    st.title("Survey analytics")
    df = validate_survey(dataset("survey"))
    column = st.selectbox("Question", list(ALLOWED))
    shown = summarise(df)[column]
    bar({k: v for k, v in shown["counts"].items() if v is not None}, column, "responses")
    st.caption(f"Missing: {shown['missing_pct']}%. Groups under 10 are hidden.")

def association():
    st.title("Statistical association")
    df = validate_survey(dataset("survey"))
    cols = list(ALLOWED)
    x = st.selectbox("Variable X", cols, index=cols.index("reuse_frequency"))
    y = st.selectbox("Variable Y", cols, index=cols.index("password_manager"))
    z = st.selectbox("Control for", [c for c in cols if c not in (x, y)])
    if x == y:
        st.error("Choose two different variables.")
        return
    if st.button("Run tests"):
        with st.spinner("Permuting"):
            r = mi_test(df[x], df[y], df[z])
        log("association", "survey", r["n"], {"x": x, "y": y, "given": z, **r})
        st.write(f"n = {r['n']}, conditional MI = {r['mi_bits']:.4f} bits, p = {r['p']:.3f}")
        st.caption("p is not corrected for repeated runs. Association is not causation.")
        if set(df[y].dropna()) == {"yes", "no"}:
            try:
                st.dataframe(logistic(df, y, [x, z])["terms"])
            except ValueError as exc:
                st.error(str(exc))

def model_evaluation():
    st.title("Model evaluation")
    df = validate_survey(dataset("survey"))
    preds = st.multiselect("Predictors", [c for c in ALLOWED if c != "password_manager"],
                           ["reuse_frequency", "language_cohort"])
    st.write("Outcome: password manager use. 5-fold cross-validation.")
    if preds and st.button("Evaluate model"):
        r = evaluate(df, "password_manager", preds)["cross_validation"]
        log("model", "survey", r["n"], {"predictors": preds, **r})
        a, b, c = st.columns(3)
        a.metric("AUC", f"{r['auc']:.3f}", help="95%% CI %.3f to %.3f" % tuple(r["auc_ci95"]))
        b.metric("Accuracy", f"{r['accuracy']:.3f}")
        c.metric("Majority baseline", f"{r['majority_baseline']:.3f}")
        for w in r["warnings"]:
            st.warning(w)
        st.write(f"Calibration error: {r['calibration']['ece']:.3f}")
        st.dataframe(r["calibration"]["bins"])
