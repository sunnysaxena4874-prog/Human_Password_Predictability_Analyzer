import pytest
from semantic_ai.text_cleaning import clean
from semantic_ai.language_detection import detect
from semantic_ai.cross_media_similarity import cosine_matrix, cluster

def test_clean_keeps_hindi():
    assert clean("  नमस्ते \n दुनिया ") == "नमस्ते दुनिया"
    with pytest.raises(ValueError):
        clean("   ")

def test_language():
    assert detect("नमस्ते")["language"] == "hi"
    assert detect("hello")["language"] == "en"
    assert detect("123")["language"] == "unknown"

def test_cosine_hand_values():
    m = cosine_matrix([[1, 0], [0, 1], [1, 1]])
    assert m[0, 1] == 0 and m[0, 2] == pytest.approx(2 ** -0.5)

def test_cluster_separates():
    lab = cluster([[0, 0], [0, .1], [9, 9], [9, 9.1]], k=2)["labels"]
    assert lab[0] == lab[1] != lab[2] == lab[3]
