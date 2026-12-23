# 2. Create a string `word = "mississippi"`. 
# Using set comprehension, create a set of unique letters in uppercase, 
# excluding the letter `"s"`. Print the set.

word = "mississippi"

unique_letters = {i for i in word.upper() if i != "S"}
print(unique_letters)