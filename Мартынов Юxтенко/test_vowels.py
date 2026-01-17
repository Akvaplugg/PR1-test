import pytest
from main import count_vowels

@pytest.mark.parametrize("text, expected", [
    ("Привет", 2),
    ("Hello", 2),
    ("", 0),
    ("Какие у вас планы?", 7),
])
def test_count_vowels(text, expected):
    assert count_vowels(text) == expected
