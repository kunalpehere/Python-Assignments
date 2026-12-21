# 7. Create a list of tuples items = [("pen", 10), ("notebook", 45), ("eraser", 5)] and 
# convert it into a dictionary using dict(). 
# Then calculate and print the total price of all items using a for loop.

items = [("pen", 10), ("notebook", 45), ("eraser", 5)]

dict1 = dict(items)

total_price = 0

for price in dict1.values():
    total_price += price

print("Dictionary:", dict1)
print("Total Price:", total_price)