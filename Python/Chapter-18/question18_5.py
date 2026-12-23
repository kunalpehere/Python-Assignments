# 5. Create a list `fruits = ["apple", "banana", "kiwi", "mango", "fig"]`. 
# Using dictionary comprehension, create a dictionary 
# where the key is the fruit name in title case and 
# the value is the number of letters, 
# only for fruits with 4 or more letters.

fruits = ["apple", "banana", "kiwi", "mango", "fig"]

new_dict = {fruit.title(): len(fruits) for fruit in fruits if len(fruit) >= 4}
print(new_dict)