# 9. Create a list numbers = [2, 3, 2, 4, 3, 5]. Use map() with a lambda function to multiply
# each number by 10. Print the result as a list, then as a tuple, then as a set. Write a
# comment explaining why the set has fewer values.

numbers = [2, 3, 2, 4, 3, 5]

multiplied = list(map(lambda m: m * 10, numbers))

print("List:", multiplied)
print("Tuple:", tuple(multiplied))
print("Set:", set(multiplied))

# The set has fewer values (4 instead of 6) because sets do not allow
# duplicate elements—repeated results like 20 and 30 are collapsed into one.