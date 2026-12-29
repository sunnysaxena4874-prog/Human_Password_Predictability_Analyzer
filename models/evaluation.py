import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder
from models.calibration import reliability

def _score(y, p, seed=42, n_boot=1000) -> dict:
    rng = np.random.default_rng(seed)
    aucs = []
    while len(aucs) < n_boot:
        i = rng.integers(0, len(y), len(y))
        if len(set(y[i])) == 2:
            aucs.append(roc_auc_score(y[i], p[i]))
    lo, hi = np.quantile(aucs, [0.025, 0.975])
    base = max(y.mean(), 1 - y.mean())
    out = {"n": len(y), "auc": float(roc_auc_score(y, p)), "auc_ci95": [float(lo), float(hi)],
           "accuracy": float(((p >= 0.5) == y).mean()), "majority_baseline": float(base),
           "calibration": reliability(y, p)}
    out["warnings"] = ["AUC interval includes 0.5: no evidence of predictive value"] if lo <= 0.5 else []
    return out

def evaluate(train, outcome, predictors, external=None, positive="yes", folds=5, seed=42) -> dict:
    def xy(df):
        d = df[[outcome, *predictors]].dropna()
        return d[predictors], (d[outcome] == positive).to_numpy().astype(int)
    x, y = xy(train)
    if min(np.bincount(y, minlength=2)) < folds:
        raise ValueError("Too few samples per class for cross-validation")
    model = make_pipeline(OneHotEncoder(handle_unknown="ignore"), LogisticRegression(max_iter=1000))
    cv = StratifiedKFold(folds, shuffle=True, random_state=seed)
    oof = cross_val_predict(model, x, y, cv=cv, method="predict_proba")[:, 1]
    result = {"cross_validation": _score(y, oof, seed), "external": None}
    if external is not None:
        xe, ye = xy(external)
        result["external"] = _score(ye, model.fit(x, y).predict_proba(xe)[:, 1], seed)
    return result
