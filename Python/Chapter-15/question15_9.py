# 9. Create a set ratings = {4, 5, 3, 5, 4, 2}. 
# Print the number of unique ratings, the highest and lowest rating, 
# the sum of unique ratings, and the ratings in ascending order using sorted().

ratings = {4, 5, 3, 5, 4, 2}

print("Number of unique ratings:", len(ratings))
print("Highest rating:", max(ratings))
print("Lowest rating:", min(ratings))
print("Sum of unique ratings:", sum(ratings))
print("Ascending order:", sorted(ratings))