import pytest
from plates import is_valid

@pytest.mark.parametrize("plate", ["CS50", "HELLO", "OUT21"])
def test_valid_plates(plate):
    assert is_valid(plate)

@pytest.mark.parametrize("plate", ["A", "ABCDEFG"])
def test_invalid_length(plate):
    assert not is_valid(plate)

@pytest.mark.parametrize("plate", ["1CS50", "5HELLO"])
def test_non_letter_start(plate):
    assert not is_valid(plate)

@pytest.mark.parametrize("plate", ["CS 50", "HI!!", "GO-123"])
def test_invalid_characters(plate):
    assert not is_valid(plate)

@pytest.mark.parametrize("plate", ["CS50P", "CS05", "CS0123"])
def test_number_placement(plate):
    assert not is_valid(plate)
