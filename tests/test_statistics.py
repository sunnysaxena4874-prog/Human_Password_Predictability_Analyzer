import pytest
from analytics.character_stats import analyse

def test_aggregates():
    r = analyse(["aaB1"] * 10)
    assert r["length"]["mean"] == 4
    assert r["length"]["mean_ci95"] == [4.0, 4.0]
    assert r["class_proportions"] == {"lower": .5, "upper": .25, "digit": .25, "other": 0}
    assert r["share_with_adjacent_repeat"] == 1

def test_small_sample_rejected():
    with pytest.raises(ValueError):
        analyse(["abc"])
