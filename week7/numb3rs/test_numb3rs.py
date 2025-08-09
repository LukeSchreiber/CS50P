from numb3rs import validate


def test_valid_addresses():
    assert validate("127.0.0.1") == True
    assert validate("192.168.1.1") == True
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True


def test_invalid_numbers():
    assert validate("256.100.100.100") == False
    assert validate("100.256.100.100") == False
    assert validate("100.100.256.100") == False
    assert validate("100.100.100.256") == False


def test_invalid_format():
    assert validate("1.2.3") == False
    assert validate("1.2.3.4.5") == False
    assert validate("cat") == False
    assert validate("...") == False
    assert validate("1...1") == False


def test_leading_zeros():
    assert validate("192.168.001.1") == False
    assert validate("01.02.03.04") == False
    assert validate("001.2.3.4") == False
