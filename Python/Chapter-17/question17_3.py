# 3. Create a dictionary `sales = {"Mon": 1200, "Tue": 0, "Wed": 3400, "Thu": 2100}`. 
# Using a `for` loop on `values()`, find and print the highest sale amount and 
# the day it happened, without using `max()` directly on the dictionary.

sales = {"Mon": 1200, "Tue": 0, "Wed": 3400, "Thu": 2100}

highest_sale = None
for sale in sales.values():
    if highest_sale is None or sale > highest_sale:
        highest_sale = sale

best_day = None
for day, amount in sales.items():
    if amount == highest_sale:
        best_day = day
        break

print("Highest Sale: ", highest_sale)
print("Day:", best_day)
