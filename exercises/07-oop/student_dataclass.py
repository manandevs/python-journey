# Exercise: Student Dataclass

# IMPORT dataclass
from dataclasses import dataclass


# CREATE a dataclass named 'Student'
@dataclass
class Student:
    name: str    # ADD name
    age: int     # ADD age
    course: str  # ADD course


# CREATE a Student object
student = Student("Ali", 21, "Python")

# DISPLAY the object
print(student)