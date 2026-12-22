# 8. Create a list `words = ["sky", "elephant", "sun", "notebook", "tree", "chocolate"]`. 
# Using list comprehension, create a new list containing only the words with more than 4 letters, converted to uppercase.

words = ["sky", "elephant", "sun", "notebook", "tree", "chocolate"]

long_words_upper = [word.upper() for word in words if len(word) > 4]

print(long_words_upper)