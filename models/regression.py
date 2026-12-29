import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

def logistic(df: pd.DataFrame, outcome: str, predictors: list, positive="yes") -> dict:
    d = df[[outcome, *predictors]].dropna().copy()
    d["y"] = (d[outcome] == positive).astype(int)
    events = min(d.y.sum(), len(d) - d.y.sum())
    if events < 10 * len(predictors) or events < 10:
        raise ValueError("Too few events for this model")
    fit = smf.logit("y ~ " + " + ".join(f"C({p})" for p in predictors), d).fit(disp=False)
    if not fit.mle_retvals["converged"] or not np.isfinite(fit.bse).all():
        raise ValueError("Model did not converge (possible separation)")
    ci = np.exp(fit.conf_int())
    return {"n": len(d), "dropped_missing": len(df) - len(d),
            "terms": [{"term": t, "coef": float(fit.params[t]),
                       "odds_ratio": float(np.exp(fit.params[t])),
                       "ci95": [float(ci.loc[t, 0]), float(ci.loc[t, 1])],
                       "p": float(fit.pvalues[t])} for t in fit.params.index]}
