# 10. A shop gives a free gift if any one of these conditions is true: the bill amount is 2000 or more, 
# the customer is a premium member ("yes"), or today is the customer's birthday ("yes"). 
# Ask the user for these three details and use any() to print whether the customer gets a free gift.

bill_amount = float(input("Enter the bill amount: "))

is_premium = input("Are you a premium member? (yes/no): ").strip().lower() == "yes"

is_birthday = input("Is today is your birthday? (yes/no): ").strip().lower() == "yes"

free_gift = any((bill_amount >= 2000, is_premium, is_birthday))

if free_gift:
    print("Congratulations! You get a free gift.")
else:
    print("Sorry, you do not get a free gift.")