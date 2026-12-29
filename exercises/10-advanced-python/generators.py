# // Exercise: Number Generator

# CREATE a generator function
def number_generator():

# GENERATE numbers from 1 to 10
    for number in range(1,11):

# USE yield instead of return
        yield number

# LOOP through the generator
for number in number_generator():

# DISPLAY each number
    print(number)


def with_return():
    return 1
    return 2  # never runs


def with_yield():
    yield 1
    yield 2  # runs when the next value is requested


print(with_return())       # 1
print(list(with_yield()))  # [1, 2]