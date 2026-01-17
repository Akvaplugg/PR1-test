import pytest
from main import factorial

@pytest.mark.parametrize("input_value, expected", [
    (0, 1),
    (1, 1),
    (5, 120),
    (4, 24),
])
def test_factorial(input_value, expected):
    assert factorial(input_value) == expected

def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-1)
