# // Exercise: Context Manager

# CREATE a custom context manager
class MyContextManager:

# IMPLEMENT __enter__
    def __enter__(self):
        print("Entering the context")
        return self

# IMPLEMENT __exit__
    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting the context")
        return False
    
# DISPLAY a message when entering

# DISPLAY a message when exiting

# USE the context manager with 'with'
with MyContextManager():
    print("Inside the with block")