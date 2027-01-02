import pytest
from src.functions.operations import *

# Tests for arithmetic addition
def test_add():
    assert add(2,3) == 5
    assert add(3,7) == 10
    assert add(-10,3) == -7

# Tests for arithmetic subtraction
def test_subtract():
    assert subtract(5,5) == 0
    assert subtract(5,6) == -1
    assert subtract(10,3) == 7

# Tests for arithmetic multiplication
def test_multiply():
    assert multiply(2,3) == 6
    assert multiply(-1,1) == -1
    assert multiply(10,0) == 0

# Tests for arithmetic division         
def test_divide():
    assert divide(6,3) == 2
    assert divide(5,2) == 2.5
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)

# Tests for bitwise AND
def test_bitwise_and():
    assert bitwise_and(5,3) ==1
    assert bitwise_and(7,7) == 7
    assert bitwise_and(0,7) == 0

# Tests for bitwise OR
def test_bitwise_or():
    assert bitwise_or(5,3) == 7
    assert bitwise_or(7,7) == 7
    assert bitwise_or(0,7) == 7

# Tests for bitwise XOR
def test_bitwise_xor():
    assert bitwise_xor(5,3) == 6
    assert bitwise_xor(7,7) == 0
    assert bitwise_xor(0,7) == 7

# Tests for bitwise NOT
def test_bitwise_not():
    assert bitwise_not(5) == -6
    assert bitwise_not(0) == -1
    assert bitwise_not(-1) == 0

# Tests for find_even_odd function
def test_find_even_odd(capfd):
    numbers = [3, 9, 1, 10, 5, 2, 8]
    find_even_odd(numbers)
    captured = capfd.readouterr()
    expected_output = (
        "3 is odd\n"
        "9 is odd\n"
        "1 is odd\n"
        "10 is even\n"
        "5 is odd\n"
        "2 is even\n"
        "8 is even\n"
    )
    assert captured.out == expected_output

    