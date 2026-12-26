# // Exercise: Abstract Class

# IMPORT ABC and abstractmethod
from abc import ABC, abstractmethod
from math import pi

# CREATE an abstract class named 'Shape'
class Shape(ABC):

# CREATE an abstract method named 'area'
    @abstractmethod
    def area(self):
        pass

# CREATE child classes
class Rectangle(Shape):
    def __init__(self,  width, height):
        self.width = width
        self.height = height

# IMPLEMENT the area method
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, raduis):
        self.raduis = raduis

    def area(self):
        return pi * self.raduis ** 2
    
# CREATE objects and DISPLAY the results
rectangle = Rectangle(5, 3)
circle = Circle(4)

print(f"Rectangle area: {rectangle.area():.2f}")  # 15.00
print(f"Circle area: {circle.area():.2f}")        # 50.27