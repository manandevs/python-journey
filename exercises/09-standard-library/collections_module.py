# Exercise: Counter

# IMPORT Counter from collections
from collections import Counter

# CREATE a list containing repeated values
fruits = ["apple", "banana", "apple", "mango", "banana", "apple"]

# COUNT how many times each value appears
fruit_count = Counter(fruits)

# DISPLAY the result
print(fruit_count)


# Exercise: defaultdict
from collections import defaultdict

# CREATE a defaultdict
students = defaultdict(list)

# STORE multiple values
students["Python"].append("Ali")
students["Python"].append("Sara")
students["JavaScript"].append("Ahmed")

# DISPLAY the result
print(dict(students))