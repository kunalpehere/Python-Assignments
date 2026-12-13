# 3. Create a dictionary capitals = {"Maharashtra": "Mumbai", "Gujarat": "Gandhinagar", "Karnataka": "Bengaluru"}. 
# Convert it into a list and print it. Then use a for loop on this list to print each state and its capital.

capitals = {
    "Maharashtra": "Mumbai", 
    "Gujarat": "Gandhinagar", 
    "Karnataka": "Bengaluru"
}

list_capitals = list(capitals)
print(list_capitals)


for state in list_capitals:
    print(f"{state} -> {capitals[state]}")
