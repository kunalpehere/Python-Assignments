# 10. Write a function named `show_offer()` 
# that prints `"10% off today"`. 
# Below it, write another function 
# with the same name that prints `
# "Buy 1 Get 1 free"`. Call `show_offer()` 
# and write a comment explaining which message 
# was printed and why. 
# Then try calling a function before defining it, 
# and write a comment about the error.

def show_offer():
    print("10% off today")


def show_offer():
    print("Buy 1 Get 1 free")


show_offer()
# Output: "Buy 1 Get 1 free"
# Explanation: Defining a second function with the same name (`show_offer`)
# overwrites/rebinds the earlier function reference in the current scope.
# When `show_offer()` is called afterward, only the latest definition runs.


# Calling a function before its `def` statement runs:
# greet_customer()
# Error: NameError: name 'greet_customer' is not defined
# Explanation: Python executes statements top-to-bottom. A `def` statement
# creates the function object and binds the name when reached during
# execution, so calling it earlier in the file raises a NameError.


def greet_customer():
    print("Welcome to our store!")