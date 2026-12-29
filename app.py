import streamlit as st
from dashboard.pages import data_pages as d, analysis_pages as a, semantic_page as m, report_page as p

st.set_page_config(page_title="HPPA", layout="wide")
pages = [(d.overview, "Overview"), (d.dataset_manager, "Dataset manager"),
         (a.structural, "Structural analytics"), (a.survey, "Survey analytics"),
         (a.association, "Statistical association"), (a.model_evaluation, "Model evaluation"),
         (m.semantic, "Semantic AI explorer"), (p.reports, "Research reports")]
st.navigation([st.Page(f, title=t, url_path=f.__name__) for f, t in pages]).run()
