# Exercise: Animal Inheritance

# Parent class
class Animal:
    def sound(self):
        print("The animal makes a sound")


# Child class that inherits from Animal
class Dog(Animal):
    def bark(self):
        print("Woof! Woof!")


# Create a Dog object
dog = Dog()

# Call its methods
dog.sound()  # inherited from Animal
dog.bark()   # defined in Dog