from app import greet, add


def test_greet():
    assert greet("Python") == "Hello, Python!"


def test_add():
    assert add(10, 5) == 15


def test_add_negative():
    assert add(-5, 3) == -2
