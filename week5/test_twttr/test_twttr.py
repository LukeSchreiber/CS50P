from twttr import shorten  # Import shorten function

def test_shorten_lowercase():
    assert shorten("twitter") == "twttr"

def test_shorten_uppercase():
    assert shorten("HELLO") == "HLL"

def test_shorten_mixed():
    assert shorten("ApPlE") == "pPl"

def test_shorten_novowels():
    assert shorten("rhythm") == "rhythm"

def test_shorten_numbers():
    assert shorten("123abc") == "123bc"

def test_shorten_punctiation():
    assert shorten("!@#$%^&*()<>?:") == "!@#$%^&*()<>?:"
