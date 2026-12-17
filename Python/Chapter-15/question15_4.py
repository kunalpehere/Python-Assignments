# 4. Print the hash() value of 25, "india" and (1, 2). 
# Then try hash([1, 2]) and write a comment explaining why a list cannot be stored inside a set.

print(hash(25))
print(hash("india"))
print(hash((1, 2)))

# print(hash([1, 2]))
# TypeError: unhashable type: 'list'
# A list cannot be stored in a set because sets require hashable elements,
# and lists are mutable (unhashable)—their contents can change after creation,
# so Python does not allow them as set elements.