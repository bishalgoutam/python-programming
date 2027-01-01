# test_greetings.py
from src.functions.greetings import greet, greet_msg
import pytest

def test_greet(capsys):
    greet("John")
    
    # Capture the standard output and standard error
    captured = capsys.readouterr()
    
    # Note: print() automatically adds a newline (\n) at the end
    assert captured.out == "Hello, John!\n"

def test_greet_msg(capsys):
    greet_msg("John", "Good morning!")
    
    captured = capsys.readouterr()
    assert captured.out == "Hello, John! Good morning!\n"
