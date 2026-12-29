import pandas as pd, pytest
from analytics.association import mutual_information, conditional_mi
from models.regression import logistic
from survey.schema import validate_survey

def test_mi_hand_values():
    assert mutual_information([0, 1] * 10, [0, 1] * 10) == pytest.approx(1.0)
    assert mutual_information([0, 0, 1, 1], [0, 1, 0, 1]) == pytest.approx(0.0)

def test_confounder_removes_association():
    v = [0, 1] * 10
    assert conditional_mi(v, v, v) == pytest.approx(0.0)

def test_odds_ratio_hand_value():
    # group a: 30 yes / 10 no (odds 3); group b: 10 yes / 30 no (odds 1/3); OR b:a = 1/9
    d = pd.DataFrame({"g": ["a"] * 40 + ["b"] * 40,
                      "y": ["yes"] * 30 + ["no"] * 10 + ["yes"] * 10 + ["no"] * 30})
    assert logistic(d, "y", ["g"])["terms"][1]["odds_ratio"] == pytest.approx(1 / 9, rel=1e-4)

def test_bad_survey_rejected():
    with pytest.raises(ValueError):
        validate_survey(pd.DataFrame({"participant_id": ["a"]}))
