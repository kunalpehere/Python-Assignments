# 7. Create a list menu = ["pizza", "burger", "pasta", "sandwich"]. 
# Ask the user to enter a food item and, using in, print "Available" or "Not available".

menu = ["pizza", "burger", "pasta", "sandwich"]

user_input = input("Enter a food item: ").strip().lower()

if user_input in menu:
    print("Available")
else:
    print("Not available")