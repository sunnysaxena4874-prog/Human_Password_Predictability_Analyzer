import pandas as pd
from reports.report_builder import build
from reports.export import to_html, to_pdf
from dashboard.components.common import SYN

def test_report_has_no_raw_samples():
    s = pd.read_csv(SYN / "synthetic_structural_dataset.csv")
    r = build(s, pd.read_csv(SYN / "synthetic_survey_dataset.csv"), "SYNTHETIC")
    html = to_html(r)
    assert "Limitations" in html and to_pdf(r).startswith(b"%PDF")
    assert not any(v in html for v in s["synthetic_sample"])
