import pytest
from src.functions.problem_solving import *

# Test for convert_temperature function
def test_convert_temperature():
    assert convert_temperature(0) == 32
    assert convert_temperature(10) == 50
    assert convert_temperature(25) == 77
    assert convert_temperature(32) == 89.6
    assert convert_temperature(100) == 212
