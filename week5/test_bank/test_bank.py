from bank import value

def test_hello_cases():
    assert value("hello") == 0
    assert value("Hello there") == 0
    assert value("   HELLO, friend") == 0

def test_h_but_not_hello():
    assert value("hi") == 20
    assert value("hey") == 20
    assert value("  HOWDY") == 20

def test_other_greetings():
    assert value("yo") == 100
    assert value("what’s up") == 100
    assert value("   sup") == 100
