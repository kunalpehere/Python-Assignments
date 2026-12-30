# 10. Create two lists, items = ["pen", "book", "bag"] and prices = [10, 250, 800]. 
# Use map() with a lambda function that takes two arguments to create a list of sentences like "pen costs Rs. 10".
# (Hint: map() can take two lists, map(lambda a, b: ..., items, prices).)

items = ["pen", "book", "bag"]

prices = [10, 250, 800]

output = list(map(lambda items, prices: f"{items} cost Rs. {prices}", items, prices))
print(output)