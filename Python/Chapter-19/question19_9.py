# 9. Write a function `get_min_max(numbers)` that takes a list and 
# returns both the smallest and largest number. 
# Store the result in two variables and print them. 
# Then store the result in one variable, print it and its `type()`, and write a comment about what you observe.

def get_min_max(numbers):
    return min(numbers), max(numbers)


nums = [1, 2, 3, 4, 5]

# 1. Store the returned values in two variables and print them
smallest, largest = get_min_max(nums)
print("Smallest:", smallest)
print("Largest:", largest)

# 2. Store the result in one variable, print it and its type()
result = get_min_max(nums)
print("Single variable result:", result)
print("Type of result:", type(result))

# Comment: When a function returns multiple values separated by commas, Python
# packs them into a single tuple (`<class 'tuple'>`). Storing it in one variable
# keeps that tuple intact, while assigning to two variables unpacks both values
# directly into `smallest` and `largest`.