# 8. Create a list fruits = ["apple", "banana", "cherry"]. Print its id(). 
# Change "banana" to "mango" using indexing, then print the list and its id() again. 
# Write a comment explaining what this shows.

fruits = ["apple", "banana", "cherry"]

print(id(fruits))
fruits[1] = "mango"
print(fruits, id(fruits))

# Lists are mutable, so changing an element in place updates the same list object.
# in memory rather than creating a new one—which is why id(fruits) remains unchanged.