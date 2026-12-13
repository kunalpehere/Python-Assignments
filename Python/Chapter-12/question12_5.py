# 5. Create a list team_a = ["Riya", "Aman", "Kunal"]. 
# Create an alias team_b = team_a and a clone team_c = team_a.copy(). 
# Replace "Aman" with "Neha" using team_b. 
# Print all three lists and write a comment explaining the result.

team_a = ["Riya", "Aman", "Kunal"]

team_b = team_a

team_c = team_a.copy()

team_b[1] = "Neha"

print(team_a)
print(team_b)
print(team_c)
# team_b is an alias of team_a (same list object in memory), so updating
# team_b[1] changes both team_a and team_b. team_c is a clone (separate copy),
# so it remains unaffected with "Aman".