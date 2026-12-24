# 2. Write a function `find_square(num)` that prints the square of a number but does not return anything. 
# Store the result of the function call in a variable and print it. 
# Then change the function to return the square and print the result again. 
# Write a comment about the difference.

num = int(input("Enter a number:"))

# Version 1: Prints inside function, returns None by default
def find_square(num):
    print(num * num)


result_print = find_square(num)
print("Returned value without return statement:",result_print)

# Version 2: Uses 'return' to send the square back to the caller
def find_square_return(num):
    return num * num

result_return = find_square_return(num)
print("Returned value with return statement:",result_return)

# Difference: A function without `return` only displays output when `print()` is
# used inside it and evaluates to `None` when called, whereas `return` sends the
# computed value back to the caller so it can be stored in a variable or reused.