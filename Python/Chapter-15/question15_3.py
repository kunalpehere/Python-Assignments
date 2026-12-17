# 3. Create a set flavours = {"vanilla", "chocolate", "mango"}. 
# Try to print flavours[0] and write a comment about the error. 
# Then print all flavours using a for loop.

flavours = {"vanilla", "chocolate", "mango"}

# print(flavours[0])
# TypeError: 'set' object is not subscriptable
# Because sets are unordered collections, elements do not have index positions
# and cannot be accessed using indexing or slicing.

for flavour in flavours:
    print(flavour)