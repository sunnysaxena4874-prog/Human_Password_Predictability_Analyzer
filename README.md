# HPPA - Human Password Predictability Analyzer
Defensive research tool. No password guessing or cracking. Bundled data is SYNTHETIC.

## Status
All modules are built. Run `streamlit run app.py`.
Still to verify: Windows and the real NLP models.

## Run on Windows (VS Code terminal, Python 3.12)
    py -3.12 -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python scripts/make_synthetic.py
    python -m pytest -q
    python run_analysis.py

## Flow
load (type/size check) -> privacy check -> schema check -> aggregate statistics -> SQLite + JSON

## Algorithms
- Entropy: plug-in estimate, H(X|Y) = H(X,Y) - H(Y). Per character, not per password.
- Confidence interval: percentile bootstrap of mean length.

## Limitations
- Privacy checks are heuristics and cannot prove a file is safe.
- synthetic_sample is accepted only with the synthetic label, which is self-declared.

## Comparison method (Phase 3)
Per-string features, permutation test on means, bootstrap CI of the difference, Cohen's d,
Holm correction across the six features of one run. No adjustment for confounders yet.

## NLP setup (Phase 4)
    pip install -r requirements-nlp.txt
    python run_semantic.py --download
Model versions are not yet pinned. Without models, sentiment and themes show "unavailable".

## Documentation
See docs/: ARCHITECTURE, ALGORITHMS, DEMO, LIMITATIONS.
Full setup: create the venv as above, then
    pip install -r requirements.txt -r requirements-nlp.txt
    python -m pytest -q
    streamlit run app.py
