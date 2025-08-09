from jar import Jar


def test_init():
    jar = Jar(5)
    assert jar.capacity == 5
    assert jar.size == 0

    try:
        Jar(-1)
        assert False  # Should not reach here
    except ValueError:
        assert True


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪" * 12


def test_deposit():
    jar = Jar(5)
    jar.deposit(3)
    assert jar.size == 3

    try:
        jar.deposit(3)
        assert False
    except ValueError:
        assert True


def test_withdraw():
    jar = Jar(5)
    jar.deposit(4)
    jar.withdraw(2)
    assert jar.size == 2

    try:
        jar.withdraw(5)
        assert False
    except ValueError:
        assert True
