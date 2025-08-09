import pytest
from project import clean_text, summarize, extract_terms, make_quiz

def test_clean_text():
    assert clean_text("Hello, world! This is a test.") == ["hello", "world", "this", "is", "a", "test"]
    assert clean_text("") == []
    assert clean_text("   ") == []

def test_summarize_basic():
    text = "First sentence. Second sentence. Third sentence."
    assert summarize(text, 2) == "First sentence. Second sentence."
    assert summarize(text, 5) == "First sentence. Second sentence. Third sentence."  # Fewer than requested

def test_summarize_bounds():
    text = "One sentence."
    assert summarize(text, 0) == ""
    assert summarize(text, -1) == ""
    assert summarize("", 3) == ""

def test_extract_terms_basic():
    text = "apple banana apple cherry banana apple"
    assert extract_terms(text, 3) == [("apple", 3), ("banana", 2), ("cherry", 1)]
    assert extract_terms(text, 0) == []
    assert extract_terms(text, -1) == []

def test_extract_terms_min_len():
    text = "a bb ccc dddd eeeee"
    assert extract_terms(text, 5, min_len=4) == [("dddd", 1), ("eeeee", 1)]
    assert extract_terms("", 5) == []

def test_make_quiz_basic():
    text = "First test sentence here. Second one with more words. Short."
    expected = [
        ("First test _____ here.", "sentence"),
        ("Second one _____ more words.", "with"),
    ]
    assert make_quiz(text, 3) == expected  # Skips short sentence
    assert make_quiz(text, 0) == []
    assert make_quiz("", 3) == []
