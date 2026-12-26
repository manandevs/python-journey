# Exercise: Different Sounds

# Multiple classes with the same method name
class Dog:
    def sound(self):
        print("Dog says: Woof!")


class Cat:
    def sound(self):
        print("Cat says: Meow!")


class Cow:
    def sound(self):
        print("Cow says: Moo!")


# Loop through objects
animals = [Dog(), Cat(), Cow()]

# Call the same method on every object
for animal in animals:
    animal.sound()