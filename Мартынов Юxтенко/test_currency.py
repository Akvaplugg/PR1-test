import pytest
from main import convert_rub_to_usd

@pytest.mark.parametrize("rubles, expected", [
    (100, 1.1),
    (2000, 22),
    (0, 0),
])
def test_convert_rub_to_usd(rubles, expected):
    assert convert_rub_to_usd(rubles) == pytest.approx(expected, rel=1e-2) 

