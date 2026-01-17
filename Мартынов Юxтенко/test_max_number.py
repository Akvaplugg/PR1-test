import pytest
from main import find_max

def test_find_max():
    assert find_max([1, 2, 3, 4, 5]) == 5
    assert find_max([-1, -2, -3]) == -1
    assert find_max([]) is None
    assert find_max([5]) == 5
