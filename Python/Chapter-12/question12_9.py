# 9. Create an empty list cart = []. 
# Using not and an if-else block, print "Your cart is empty" or "You have items in your cart". 
# Then add an item to the list using indexing or concatenation and check again.

cart = []

if not cart:
    print("Your cart is empty")
else:
    print("You have items in your cart")

cart = cart + ["Apple"]

if not cart:
    print("Your cart is empty")
else:
    print("You have items in your cart")