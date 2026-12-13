# 6. Using the lists from Q5, print the result of team_a is team_b, team_a is team_c, and 
# team_a == team_c. 
# Write a comment explaining why the last two results are different.

team_a = ["Riya", "Aman", "Kunal"]

team_b = team_a
team_c = team_a.copy()

team_b[1] = "Neha"

print("team_a is team_b:", team_a is team_b)

print("team_a is team_c:", team_a is team_c)
print("team_a == team_c:", team_a == team_c)

# 'is' checks whether both variables point to the same object in memory:
# team_a is team_b -> True (alias), while team_a is team_c -> False (separate copy).

# '==' compares the contents/values of the lists, not memory identity—so even
# when two distinct lists have identical elements, '==' is True while 'is' is False

# (and here, after changing index 1 to "Neha" in team_a/team_b vs "Aman" in team_c,

# team_a == team_c is also False because their elements differ).