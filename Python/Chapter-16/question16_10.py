# 10. Create an empty dictionary cart. Using not and an if-else block, print whether the cart is empty. 
# Then ask the user to enter an item name and its quantity, add it to the cart, and check the cart again.

cart = {}


if not cart:
    print("Cart is Empty")
else:
    print("Your Cart is Filled")

Item_name = input("Enter and Item Name:")
Item_quantity = int(input("Enter the quantity of item:"))

cart[Item_name] = Item_quantity

if not cart:
    print("Cart is Empty")
else:
    print("Your Cart is Filled")

print("Cart Content:", cart)