# 10. Ask the user to enter the number of units of electricity used. 
# Calculate the bill using an if-elif-else block: 
# up to 100 units → Rs. 5 per unit, 
# 101 to 200 units → Rs. 7 per unit, 
# above 200 units → Rs. 10 per unit. 
# Print the final bill using the format() method.

electricity_units = input("Enter the number of units of electricity used: ")
user_units = int(electricity_units)

units_till100 = 5
units_till200 = 7
units_above200 = 10

if user_units <= 100:
    bill = user_units * units_till100
elif user_units <= 200:
    bill = user_units * units_till200
else:
    bill = user_units * units_above200

print("Final bill is: Rs. {}".format(bill))
