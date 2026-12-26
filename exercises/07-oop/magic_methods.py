# Exercise: Custom String Representation

# CREATE a class named 'Book'
class Book:

# ADD title and author
    def __init__(self, title, author):
        self.title = title
        self.author = author

# CREATE the __str__ magic method
    def __str__(self):
        # RETURN a readable description
        return f"'{self.title}' by {self.author}"

# CREATE an object
book = Book("Atomic Habits", "James Clear")

# DISPLAY the object
print(book)