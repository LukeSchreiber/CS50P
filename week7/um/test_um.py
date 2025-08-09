import pytest
from um import count


def test_standalone_um():
    assert count("um") == 1
    assert count("Um") == 1
    assert count("UM") == 1


def test_with_punctuation():
    assert count("um?") == 1
    assert count("Um, thanks for the album.") == 1
    assert count("hello, um, world") == 1
    assert count("Um, thanks, um...") == 2


def test_not_substring():
    assert count("yummy") == 0
    assert count("bumble") == 0
    assert count("umber") == 0


def test_multiple_and_mixed():
    assert count("um um um") == 3
    assert count("That's, um, great. Um, yeah.") == 2
    assert count("") == 0
