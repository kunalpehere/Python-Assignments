# 3. Write a function `calculate_bill(price, quantity)` that returns the total bill. 
# Call it once using positional arguments `(499, 3)` and 
# once using keyword arguments in reverse order `(quantity=3, price=499)`. Print both results.

def calculate_bill(price, quantity):
    return price * quantity


# Call using positional arguments
print("Using Positional Arguments:", calculate_bill(499, 3))

# Call using keyword arguments in reverse order
reversed_order = calculate_bill(quantity=3, price=499)
print("Using Keyword Arguments in reverse order:", reversed_order)

