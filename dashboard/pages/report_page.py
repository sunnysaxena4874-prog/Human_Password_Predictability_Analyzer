import streamlit as st
from reports.report_builder import build
from reports.export import to_html, to_pdf
from survey.schema import validate_survey
from dashboard.components.common import dataset

def reports():
    st.title("Research reports")
    s, q = dataset("structural"), validate_survey(dataset("survey"))
    labels = []
    for k in ("structural", "survey"):
        prov = st.session_state.get(f"{k}_prov")
        if prov:
            labels.append(f"{k}: {prov.name}, source {prov.source}, licence {prov.licence}, "
                          f"collected {prov.collected_on}, tier {prov.data_tier}")
        elif k in st.session_state:
            labels.append(f"{k}: uploaded, PROVENANCE NOT RECORDED")
        else:
            labels.append(f"{k}: SYNTHETIC DEMONSTRATION DATA, project-generated")
    if st.button("Generate report"):
        try:
            with st.spinner("Computing"):
                r = build(s, q, ". ".join(labels) + ".")
        except (ValueError, KeyError) as exc:
            st.error(f"Report failed: {exc}")
            return
        st.download_button("Download PDF", to_pdf(r), "hppa_report.pdf", "application/pdf")
        st.download_button("Download HTML", to_html(r), "hppa_report.html", "text/html")
