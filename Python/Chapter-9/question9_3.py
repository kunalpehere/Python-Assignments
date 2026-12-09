# 3. Ask the user to enter a number. 
# Using the and operator, check whether the number is between 1 and 100 (both included) 
# and print an appropriate message.

number = int(input("Enter a number: "))

if (number >= 1 and number <= 100):
    print("The input number is valid")
else:
    print("The input number is invalid")