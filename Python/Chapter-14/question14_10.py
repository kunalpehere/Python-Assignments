# 10. Create a tuple lucky_draw = (7, 3, 7, 9, 1, 7, 3). 
# Using count(), print how many times 7 and 3 appear. 
# Using index(), print the position of the first 9. 
# Then try index(5) and write a comment about the error.

lucky_draw = (7, 3, 7, 9, 1, 7, 3)

print("Count of 7:", lucky_draw.count(7))
print("Count of 3:", lucky_draw.count(3))
print("First position of 9:", lucky_draw.index(9))

# Calling lucky_draw.index(5) raises:
# ValueError: tuple.index(x): x not in tuple
# because the value 5 is not present in the tuple. print(lucky_draw.index(5))
