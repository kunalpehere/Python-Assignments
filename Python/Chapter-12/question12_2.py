# 2. Create a tuple marks = (88, 76, 91) and convert it into a list. 
# Change the second mark to 80 in the list and print it. 
# Write a comment explaining why you could not do this directly on the tuple.

marks = (88, 76, 91)

list_marks = list(marks)

list_marks[1] = 80

print(list_marks)
# Tuples are immutable, so you cannot modify an element in place (marks[1] = 80
# would raise a TypeError). Converting it to a list creates a mutable copy that
# can be updated directly.