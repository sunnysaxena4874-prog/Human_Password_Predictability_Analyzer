from sklearn.metrics import cohen_kappa_score

def agreement(predicted, expected) -> dict:
    if "unavailable" in predicted:
        return {"accuracy": None, "kappa": None}
    hits = sum(p == e for p, e in zip(predicted, expected))
    return {"accuracy": hits / len(expected), "kappa": float(cohen_kappa_score(expected, predicted))}
