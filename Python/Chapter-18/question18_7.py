# 7. Create a list `ages = [12, 25, 17, 40, 15, 19]`. 
# Using list comprehension with `if-else`, 
# create a list that contains `"Adult"` for ages 18 and 
# above and `"Minor"` for ages below 18.

ages = [12, 25, 17, 40, 15, 19]

status = ["Adult" if age >= 18 else "Minor" for age in ages]
print(status)