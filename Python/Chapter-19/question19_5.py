# 5. Write a function `convert_to_km(meters)` that returns the distance in kilometres. 
# Call it with no arguments and then with two arguments, and write a comment about the error you get in each case.

def convert_to_km(meters):
    return meters / 1000


# Valid call
print("90 meters in km:", convert_to_km(meters=90))

# Calling with no arguments:
# convert_to_km()
# Error: TypeError: convert_to_km() missing 1 required positional argument: 'meters'
# Comment: The parameter `meters` has no default value, so omitting it raises a TypeError.

# Calling with two arguments:
# convert_to_km(90, 2)
# Error: TypeError: convert_to_km() takes 1 positional argument but 2 were given
# Comment: Only one parameter (`meters`) is defined, so passing two positional arguments raises a TypeError.