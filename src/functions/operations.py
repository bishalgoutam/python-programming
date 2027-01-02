# Developed by: Bishal Goutam
# Date: 1/1/2027

# Program starts here
# function to add two numbers
def add(a,b):
    return a+b

# function to subtract two numbers
def subtract(a,b):
    return a-b

# function to multiply two numbers
def multiply(a,b):
    return a*b

# function to divide two numbers
def divide(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a/b

# function to perform bitwise AND
def bitwise_and(a,b):
    return a&b

# function to perform bitwise OR
def bitwise_or(a,b):
    return a | b

# function to perform bitwise XOR
def bitwise_xor(a,b):
    return a ^ b

# function to perform bitwise NOT
def bitwise_not(a):
    return ~a   

def find_even_odd(numbers):
    for number in numbers:
        divby_2 = number % 2
        if divby_2 == 0:
            print(f'{number} is even')
        else:
            print(f'{number} is odd')