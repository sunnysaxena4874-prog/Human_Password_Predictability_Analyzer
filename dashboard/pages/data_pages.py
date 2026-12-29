import tempfile
from datetime import date
from pathlib import Path
import pandas as pd
import streamlit as st
from core.data_loader import load_dataset
from core.schema_validation import validate
from core.provenance import Provenance
from survey.schema import validate_survey
from dashboard.components.common import db

def overview():
    st.title("Human Password Predictability Analyzer")
    st.write("Defensive research on aggregate password practices. No password guessing.")
    with db().connect() as con:
        counts = [con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                  for t in ("datasets", "analyses", "experiments", "models")]
    for col, label, n in zip(st.columns(4), ("Datasets registered", "Analyses saved",
                                             "Experiments", "Models recorded"), counts):
        col.metric(label, n)
    st.warning("Bundled data is synthetic. Do not report its results as findings.")

def dataset_manager():
    st.title("Dataset manager")
    kind = st.radio("Dataset type", ["structural", "survey"], horizontal=True)
    up = st.file_uploader("CSV, JSON or Parquet", type=["csv", "json", "parquet"])
    if not up:
        st.write("Upload a file, or use the analysis pages with the synthetic demo data.")
        return
    with tempfile.TemporaryDirectory() as tmp:  # deleted on exit
        path = Path(tmp) / f"upload{Path(up.name).suffix.lower()}"
        path.write_bytes(up.getvalue())
        try:
            df = load_dataset(path)
            report = validate(df, ["synthetic_sample"] if kind == "structural" else [])
            if kind == "survey":
                validate_survey(df)
        except ValueError as exc:
            st.error(str(exc))
            return
    st.success(f"Passed checks: {report['rows']} rows, {report['columns']} columns, "
               f"{report['duplicate_rows']} duplicate rows")
    st.json({"missing_values": report["missing_values"], "types": report["dtypes"]}, expanded=False)
    preview = df.head(10).copy()
    if "synthetic_sample" in preview:
        preview["synthetic_sample"] = "(hidden)"
    st.dataframe(preview)
    st.session_state[kind] = df
    if st.session_state.get(f"{kind}_file") != up.file_id:  # new file, old provenance is stale
        st.session_state.pop(f"{kind}_prov", None)
        st.session_state[f"{kind}_file"] = up.file_id
    with st.form("provenance"):
        name, source = st.text_input("Name", up.name), st.text_input("Source")
        licence = st.text_input("Licence")
        when = st.date_input("Collected on", date.today())
        tier = st.selectbox("Data tier", ["synthetic", "aggregate", "approved", "consented_survey"])
        if st.form_submit_button("Save provenance"):
            try:
                prov = Provenance(name=name, source=source, licence=licence,
                                  collected_on=when, data_tier=tier)
                db().add_dataset(prov, len(df))
                st.session_state[f"{kind}_prov"] = prov
                st.success("Provenance saved")
            except ValueError:
                st.error("Fill in name, source and licence.")
