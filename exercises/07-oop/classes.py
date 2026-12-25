# Exercise: Create a Class


# CREATE a class named 'Student'
class Student:
    # ADD an __init__ method that ACCEPTS name and age
    def __init__(self, name: str, age: int) -> None:
        # STORE them as object attributes
        self.name = name
        self.age = age


# Example usage
student = Student("Amina", 20)
print(student.name, student.age)