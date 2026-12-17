# 5. Create a set using {1, True, 0, False, 1.0}. 
# Print the set and its length, and write a comment explaining why some values disappeared.

set1 = {1, True, 0, False, 1.0}

print(set1, " | Set Length is:", len(set1))
# In Python, 1, True, and 1.0 evaluate as equal (and hash identically),
# and 0 and False also evaluate as equal. Because sets disallow duplicate
# elements, True and 1.0 are treated as duplicates of 1, and False is treated
# as a duplicate of 0—leaving 2 unique elements in the set.