# Developed by: Bishal Goutam
# Date: 1/1/2027

# Program starts here
def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a/b

def bitwise_and(a,b):
    return a&b

def bitwise_or(a,b):
    return a | b

def bitwise_xor(a,b):
    return a ^ b

def bitwise_not(a):
    return ~a   