# // Exercise 1: Division Error

# ASK the user for two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# TRY to divide the first number by the second
try: 
    result = num1 / num2
    print(f"Result: {result}")

# HANDLE division by zero
except ZeroDivisionError:
# DISPLAY an error message
    print("Error: Cannot divide by zero.")


# // Exercise 2: Invalid Input

# ASK the user to enter a number, TRY converting it to an int, and HANDLE invalid input
try:
    raw_input = input("Enter a number: ")
    ex2_num1 = int(raw_input)
except ValueError:
    print("Invalid input: please enter a whole number (integer).")
else:
    print(f"Valid integer: {ex2_num1}")