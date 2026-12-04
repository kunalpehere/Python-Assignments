# 6. Ask the user to enter the total cart amount. 
# If the amount is 500 or more, print "Free delivery", 
# otherwise print how much more they need to add to get free delivery.

total_cart_amount = input("Enter the Total Cart Amount: ")

amount = int(total_cart_amount)

if (amount >= 500):
    print("Free Delivery!!")
elif (amount < 500):
    needed_amount = 500 - amount
    print(f"You need to add more items of amount {needed_amount} rupees to make total of 500 to get free delivery")
else:
    print("Invalid Input")