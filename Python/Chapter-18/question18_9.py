# 9. Write a function `print_squares_dict()` that uses dictionary comprehension 
# inside it to create a dictionary of numbers from 6 to 10 as keys and their squares as values, and prints it. Then write the function name in uppercase while calling it, and write a comment explaining the error you get.

def print_squares_dict():
    squares_dict = {n: n ** 2 for n in range(6, 11)}
    print(squares_dict)


# Calling with the exact name works:
print_squares_dict()

# Calling with uppercase letters raises a NameError:
# PRINT_SQUARES_DICT()
# Error: NameError: name 'PRINT_SQUARES_DICT' is not defined
# Explanation: Function names (and identifiers) in Python are case-sensitive.
# Because the function was defined as `print_squares_dict`, Python does not
# recognize `PRINT_SQUARES_DICT` and raises a NameError.