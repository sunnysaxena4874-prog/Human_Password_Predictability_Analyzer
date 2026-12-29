# Architecture
    file -> core (type, size, privacy, schema) -> analytics / survey / semantic_ai / models
         -> database (aggregates) -> dashboard and reports

| Folder | Responsibility |
|---|---|
| core | Loading, privacy filter, validation, provenance |
| analytics | Entropy, distributions, comparison, mutual information |
| survey | Survey schema and summaries |
| semantic_ai | Cleaning, language, sentiment, themes, similarity, clustering |
| models | Regression, cross-validation, calibration, general advice |
| database | SQLite with transactions |
| dashboard, reports | Streamlit pages, PDF and HTML |
