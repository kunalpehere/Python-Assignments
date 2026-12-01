# 8. Ask the user to enter the price of an item as a decimal number 
# (for example, 249.75) and the quantity as an integer. 
# Print the total bill amount.

item_price = input("Enter the price of an item: ")
quanity_of_item = input("Enter the quantity of item: ")

item = float(item_price)
quantity = int(quanity_of_item)

print("Total Bill Amount: ", item * quantity)