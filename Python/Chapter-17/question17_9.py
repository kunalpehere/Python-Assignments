# 9. Create a dictionary `stock = {"apples": 40, "bananas": 0, "grapes": 15, "mangoes": 0}`. 
# Using list comprehension on `items()`, create a list of fruit names that are out of stock (value is 0). 
# Then use `any()` on the stock values to print whether at least one fruit is available.

stock = {"apples": 40, "bananas": 0, "grapes": 15, "mangoes": 0}

items = [fruits for fruits, quant in stock.items() if quant == 0]
print("Out of Stock:", items)

at_least_one_available = any(stock.values())
print("At least one fruit available:", at_least_one_available)