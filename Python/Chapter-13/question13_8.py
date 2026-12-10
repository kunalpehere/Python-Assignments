# 8. Create a list votes = ["A", "B", "A", "C", "B", "A", "C", "A"]. 
# Using count(), print the number of votes for each candidate. 
# Then print the position of the first vote for "C" using index().

votes = ["A", "B", "A", "C", "B", "A", "C", "A"]

print(votes.count("A"))
print(votes.count("B"))
print(votes.count("C"))

print("First Index of vote for C:",votes.index("C"))