# 2. Create two variables, a = ("Python") and b = ("Python",). 
# Print both values and their type(). Write a comment explaining the difference.

a = ("Python")  
b = ("Python",)

print(a, type(a),"and",b,type(b))
# `a` has no trailing comma, so the parentheses only group the string "Python" (type: str).
# `b` has a trailing comma, which makes it a single-element tuple (type: tuple).