# 4. Ask the user to enter the name of a day. 
# Using the or operator, print "Gym is closed" if the day is "Sunday" or "Wednesday", 
# otherwise print "Gym is open".

day_name = input("Enter the name of a day from a week: ")

if (day_name == "Sunday" or day_name =="Wednesday"):
    print("Gym is closed")
else:
    print("Gym is open")