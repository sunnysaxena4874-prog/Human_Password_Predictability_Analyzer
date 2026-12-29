import pandas as pd, pytest
from models.calibration import reliability
from models.evaluation import evaluate
from models.risk_assessment import self_check

def test_calibration_hand_values():
    r = reliability([0, 1], [0.25, 0.75])
    assert r["ece"] == pytest.approx(0.25) and r["brier"] == pytest.approx(0.0625)

def test_perfect_predictor():
    d = pd.DataFrame({"g": ["a", "b"] * 50, "y": ["yes", "no"] * 50})
    r = evaluate(d, "y", ["g"], external=d)
    assert r["cross_validation"]["auc"] == 1 and r["external"]["auc"] == 1

def test_self_check_never_echoes():
    assert "zzzz" not in " ".join(self_check("zzzz"))
    assert any("15" in n for n in self_check("short"))
