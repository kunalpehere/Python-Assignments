# 1. Create a string word = "banana". 
# Convert it into a list using list() and print it. 
# Then convert the same string into a set and back into a list, 
# and write a comment about what changed.

word = "banana"

List_fruit = list(word)
print(List_fruit)

Set_fruit = set(word)
print(Set_fruit)

back_to_list = list(word)
print(back_to_list)
# Converting the string to a set removes duplicate characters ('a' and 'n') and discards order, 
# converting that set back to a list gives a shorter list with unique characters in an arbitrary order.
