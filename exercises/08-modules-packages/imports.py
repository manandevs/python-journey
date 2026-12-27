# Exercise: Import a Module

# IMPORT the math module
import math

# USE math to calculate the square root of a number
number = int(input("Enter a number to calculate the square root of that number: "))

number_square_root = math.sqrt(number)

# DISPLAY the result
print(f"Result: {number_square_root}")

# IMPORT a specific function from a module
from math import factorial

# USE the imported function
number_factorial = factorial(number)
print(number_factorial)