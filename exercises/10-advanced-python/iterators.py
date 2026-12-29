# // Exercise: Custom Iterator

# CREATE a class for an iterator
class NumberIterator():
    def __init__(self):
        self.current = 1

# IMPLEMENT __iter__
    def __iter__(self):
        return self

# IMPLEMENT __next__
    def __next__(self):
        if (self.current > 5):

# STOP using StopIteration
            raise StopIteration

# GENERATE numbers from 1 to 5
        number = self.current
        self.current += 1
        return number
        
for num in NumberIterator():
    print(num)