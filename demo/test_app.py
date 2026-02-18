import pytest
from demo.app import add, divide, multiply


def test_add():
    assert add(2, 3) == 5


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    # This will fail!
    result = divide(10, 0)
    assert result == 0


def test_multiply():
    # This will fail due to bug in multiply function!
    assert multiply(3, 4) == 12
