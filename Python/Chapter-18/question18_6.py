# 6. Create a dictionary `prices = {"pen": 20, "bag": 800, "book": 350, "bottle": 150}`. 
# Using dictionary comprehension on `items()`, 
# create a new dictionary with a 10% discount applied to every price.

prices = {"pen": 20, "bag": 800, "book": 350, "bottle": 150}

discount = {item: price * 0.9 for item, price in prices.items()}
print(discount)