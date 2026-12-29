# Exercise: Random Values

# IMPORT random
import random

# GENERATE a random number
number = random.randint(1, 100)

# SELECT a random item from a list
fruits = ["apple", "banana", "mango", "orange"]
fruit = random.choice(fruits)

# SHUFFLE a list
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)

# DISPLAY the results
print(f"Random number: {number}")
print(f"Random fruit: {fruit}")
print(f"Shuffled list: {numbers}")