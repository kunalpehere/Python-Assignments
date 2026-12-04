"""
9. Ask the user to enter the temperature in degrees. Using an if-elif-else block, print:
   below 10 → "Very cold"
   10 to 24 → "Pleasant"
   25 to 34 → "Warm"
   35 and above → "Very hot"
"""

user_temperature = input("Enter your temperature in degrees: ")
temperature = int(user_temperature)

if (temperature < 10):
    print("Very Cold")
elif (temperature >= 10 and temperature <= 24):
    print("Pleasant")
elif (temperature >= 25 and temperature <= 34):
    print("Warm")
else:
    print("Very hot")


