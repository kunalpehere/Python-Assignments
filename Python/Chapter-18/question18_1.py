# 1. Create a list `scores = [12, 45, 12, 78, 45, 90, 78, 33]`. 
# Using set comprehension, create a set of unique scores and print it along with its length.

scores = [12, 45, 12, 78, 45, 90, 78, 33]

unique_scores = {i for i in scores}
print("Unique scores:", unique_scores)
print("Number of unique scores:", len(unique_scores))