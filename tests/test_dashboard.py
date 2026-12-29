import pytest
from streamlit.testing.v1 import AppTest

def script(module, name):
    import importlib
    getattr(importlib.import_module(f"dashboard.pages.{module}"), name)()

@pytest.mark.parametrize("module,name,button", [
    ("data_pages", "overview", False), ("data_pages", "dataset_manager", False),
    ("analysis_pages", "structural", False), ("analysis_pages", "survey", False),
    ("analysis_pages", "association", True), ("analysis_pages", "model_evaluation", True),
    ("semantic_page", "semantic", True), ("report_page", "reports", True)])
def test_page_runs(module, name, button):
    at = AppTest.from_function(script, args=(module, name), default_timeout=60).run()
    if button:
        at.button[0].click().run()
    assert not at.exception and not at.error

def test_app_starts():
    assert not AppTest.from_file("../app.py", default_timeout=60).run().exception
