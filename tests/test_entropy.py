import pytest
from analytics.entropy import shannon_entropy, conditional_entropy, next_char_entropy

def test_shannon_hand_values():
    assert shannon_entropy("aabb") == pytest.approx(1.0)
    assert shannon_entropy("aaaa") == pytest.approx(0.0)
    assert shannon_entropy("abcd") == pytest.approx(2.0)

def test_conditional_hand_value():
    # Y=0: x in {a,b} (1 bit, weight .5); Y=1: always a (0 bits)
    assert conditional_entropy([("a", 0), ("b", 0), ("a", 1), ("a", 1)]) == pytest.approx(0.5)

def test_predictable_sequence():
    assert next_char_entropy(["abababab"]) == pytest.approx(0.0)

def test_empty_rejected():
    with pytest.raises(ValueError):
        shannon_entropy("")
