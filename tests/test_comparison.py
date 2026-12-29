import pytest
from analytics.statistical_tests import holm, permutation_test, cohens_d
from analytics.cohort_comparison import compare

def test_holm_hand_values():
    assert holm([0.01, 0.04, 0.03]) == pytest.approx([0.03, 0.06, 0.06])

def test_cohens_d():
    assert cohens_d([1, 2, 3], [2, 3, 4]) == pytest.approx(-1.0)

def test_permutation_extremes():
    assert permutation_test([1] * 20, [1] * 20, 200) == 1.0
    assert permutation_test([0] * 20, [9] * 20, 999) == pytest.approx(0.001)

def test_compare_identical():
    rows = compare(["ab1"] * 10, ["ab1"] * 10, n_perm=100)
    assert all(r["p_holm"] == 1.0 for r in rows)
