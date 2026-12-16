# 6. Create a tuple gps_location = (18.52, 73.85). 
# Try to change the first value to 19.0 and write a comment about the error. 
# Then create a new tuple with the updated location using slicing and concatenation.

gps_location = (18.52, 73.85)

# Tried to modify a tuple in place raises:
# TypeError: 'tuple' object does not support item assignment
# because tuples are immutable.
# gps_location[0] = 19.0

new_tuple = (19.0,) + gps_location[1:]
print("original tuple:", gps_location)
print("New tuple:", new_tuple)