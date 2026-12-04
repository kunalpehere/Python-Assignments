# 7. Ask the user to enter the current battery percentage of their phone. 
# If it is less than 20, print 
# "Low battery, please charge", otherwise print "Battery is fine".

batter_percentage = input("Enter your phone's current battery percentage: ")

current_battery = int(batter_percentage)

if (current_battery < 20):
    print("Low battery, please charge")
else:
    print("Battery is fine")