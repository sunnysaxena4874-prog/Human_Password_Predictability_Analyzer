from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from database.db_manager import Database

ROOT = Path(__file__).resolve().parents[2]
SYN = ROOT / "data/synthetic"

def db() -> Database:
    return Database(ROOT / "data/processed/hppa.db")

def dataset(kind: str):
    """Uploaded dataset of this kind, else the bundled synthetic one."""
    if kind in st.session_state:
        st.caption("Using your uploaded dataset.")
        return st.session_state[kind]
    st.info("SYNTHETIC DEMONSTRATION DATA. Patterns here are not research findings.")
    return pd.read_csv(SYN / f"synthetic_{kind}_dataset.csv")

def bar(mapping: dict, title: str, y="share"):
    fig = px.bar(x=list(mapping), y=list(mapping.values()), title=title, labels={"x": "", "y": y})
    fig.update_traces(marker_color="#4c9bff")
    st.plotly_chart(fig)

def log(kind: str, dataset_kind: str, n: int, results):
    """Register the dataset used and save aggregate results only."""
    from datetime import date
    from core.provenance import Provenance
    uploaded = dataset_kind in st.session_state
    prov = Provenance(name=f"{dataset_kind} ({'uploaded' if uploaded else 'synthetic demo'})",
                      source="dashboard upload" if uploaded else "bundled demo",
                      licence="unrecorded" if uploaded else "Project-generated",
                      collected_on=date.today(), data_tier="approved" if uploaded else "synthetic")
    store = db()
    store.add_analysis(store.add_dataset(prov, n), kind, results)
