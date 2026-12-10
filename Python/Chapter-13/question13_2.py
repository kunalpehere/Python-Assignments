# 2. Create a list names = ["Zoya", "aditya", "Meera", "Bhavesh"]. 
# Print the result of min(), max() and sorted() on it, 
# and write a comment explaining why "aditya" does not come first.

names = ["Zoya", "aditya", "Meera", "Bhavesh"]

print(min(names))
print(max(names))
print(sorted(names))
# Strings are compared by ASCII/Unicode values, where uppercase letters (A-Z: 65-90)
# have lower values than lowercase letters (a-z: 97-122). Because 'a' (97) is greater
# than 'B' (66), 'M' (77), and 'Z' (90), "aditya" does not come first—instead, it
# appears last in sorted() and is returned by max().