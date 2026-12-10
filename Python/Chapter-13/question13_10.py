# 10. Create a list original_scores = [56, 78, 91, 43]. 
# Make a copy using copy(), and on the copy, add 5 bonus marks to every score using a for loop with indexing. 
# Reverse the copy using reverse(). 
# Print both lists to show that the original list did not change.

original_scores = [56, 78, 91, 43]

bonus_scores = original_scores.copy()

for i in range(len(bonus_scores)):
    bonus_scores[i] = bonus_scores[i] + 5

bonus_scores.reverse()

print("Original scores:", original_scores)
print("Bonus scores (reversed):", bonus_scores)