import pytest
from main import square

@pytest.mark.parametrize("input_value, expected", [
    (2, 4),
    (-3, 9),
    (0, 0),
    (1.5, 2.25),
])
def test_square(input_value, expected):
    assert square(input_value) == expected
