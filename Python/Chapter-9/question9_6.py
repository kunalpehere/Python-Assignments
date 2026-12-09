# 6. Print the result of bool("yes"), bool("no"), bool(""), bool(" ") and bool("0"). 
# Write a comment explaining each result.

print(bool("yes")) # -> True: It is a non-empty string containing 3 characters, so it is truthy.
print(bool("no"))  # -> True: Even though the word says "no", bool() checks whether the string has content - not what the word means. Since "no" is non-empty, it is True.
print(bool(""))    # -> False: An empty string ("") has length 0 (no characters), which is falsy in python.
print(bool(" "))   # -> True: A space is still a character (length 1), so " " is a non-empty string and evaluates to True.
print(bool("0"))   # -> True: "0" is a string containing the charater '0', not the integer 0. because it is a non-empty string, it is truthy (True).