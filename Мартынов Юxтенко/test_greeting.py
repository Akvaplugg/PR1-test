import pytest
from main import greet

def test_greet():
    assert greet("Иван") == "Привет, Иван!"
    assert greet("Мария") == "Привет, Мария!"
    assert greet("") == "Привет, !"
