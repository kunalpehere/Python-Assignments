"""
6. Create a list scores = [12, 45, 67, 23, 89, 34, 56, 78]. Using slicing, print:
   a) the first three scores
   b) the last three scores
   c) every second score starting from the first
   d) the middle four scores
"""

scores = [12, 45, 67, 23, 89, 34, 56, 78]

print("The First 3 Scores are: ", scores[0:3:1])
print("The Last 3 Scores: ", scores[5:7+1:1])

print("Every Second Score starting from the first: ", scores[0:7+1:2])
print("The middle four scores: ", scores[2:6:1])