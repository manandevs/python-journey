# // Exercise: Create Your Own Module

# CREATE another Python file named 'calculator'

# CREATE functions for addition and subtraction

# IMPORT those functions into this file
from create_module.calculator import add, subtract

# CALL the functions
add_number = add(1,3)
subtract_number = subtract(1,3)

# DISPLAY the results
print(add_number, subtract_number)