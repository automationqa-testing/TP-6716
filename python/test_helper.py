import pytest
from helper import add, subtract, multiply, divide, greet, is_even


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide():
    assert divide(10, 2) == 5.0


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(5, 0)


def test_greet():
    assert greet("Alice") == "Hello, Alice!"


def test_is_even():
    assert is_even(4) is True
    assert is_even(3) is False
