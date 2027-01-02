import pytest
from src.functions.operations import *

def test_add():
    assert add(2,3) == 5
    assert add(3,7) == 10
    assert add(-10,3) == -7

def test_subtract():
    assert subtract(5,5) == 0
    assert subtract(5,6) == -1
    assert subtract(10,3) == 7

def test_multiply():
    assert multiply(2,3) == 6
    assert multiply(-1,1) == -1
    assert multiply(10,0) == 0

def test_divide():
    assert divide(6,3) == 2
    assert divide(5,2) == 2.5
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)

def test_bitwise_and():
    assert bitwise_and(5,3) ==1
    assert bitwise_and(7,7) == 7
    assert bitwise_and(0,7) == 0

def test_bitwise_or():
    assert bitwise_or(5,3) == 7
    assert bitwise_or(7,7) == 7
    assert bitwise_or(0,7) == 7

def test_bitwise_xor():
    assert bitwise_xor(5,3) == 6
    assert bitwise_xor(7,7) == 0
    assert bitwise_xor(0,7) == 7

def test_bitwise_not():
    assert bitwise_not(5) == -6
    assert bitwise_not(0) == -1
    assert bitwise_not(-1) == 0
    