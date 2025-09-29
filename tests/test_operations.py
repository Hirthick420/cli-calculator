import pytest
from calculator.operations import add, sub, mul, div

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5.0), (0, 0, 0.0), (-1, 1, 0.0), (2.5, 0.5, 3.0),
])
def test_add(a, b, expected):
    assert add(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (5, 3, 2.0), (0, 5, -5.0), (-1, -1, 0.0),
])
def test_sub(a, b, expected):
    assert sub(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 6.0), (0, 10, 0.0), (-2, 3, -6.0),
])
def test_mul(a, b, expected):
    assert mul(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (10, 2, 5.0), (-9, 3, -3.0), (2.5, 0.5, 5.0),
])
def test_div(a, b, expected):
    assert div(a, b) == expected

def test_div_by_zero():
    with pytest.raises(ZeroDivisionError):
        div(1, 0)
