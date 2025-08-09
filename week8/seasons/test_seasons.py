from datetime import date
import pytest
from seasons import parse_date, minutes_since, to_words


def test_parse_date_valid():
    assert parse_date("2000-02-29") == date(2000, 2, 29)   # leap-day ok


def test_parse_date_invalid_format():
    with pytest.raises(ValueError):
        parse_date("02/29/2000")      # wrong punctuation
    with pytest.raises(ValueError):
        parse_date("2000-13-01")      # impossible month
    with pytest.raises(ValueError):
        parse_date("1999-02-29")      # non-leap Feb 29


def test_minutes_since_non_leap_year():
    born = date(1999, 1, 1)
    today = date(2000, 1, 1)          # 365 days later
    assert minutes_since(born, today) == 365 * 24 * 60


def test_minutes_since_leap_year():
    born = date(1996, 1, 1)
    today = date(1997, 1, 1)          # 366 days later (1996 leap)
    assert minutes_since(born, today) == 366 * 24 * 60


def test_minutes_since_future_birth():
    with pytest.raises(ValueError):
        minutes_since(date(3000, 1, 1), date(2999, 12, 31))


def test_to_words_comma_and_capitalisation():
    words = to_words(1_051_200)       # 2 common-year minutes
    assert words.startswith("One million") and "," in words
