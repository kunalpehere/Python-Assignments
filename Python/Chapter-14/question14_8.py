# 8. Create a tuple rgb_red = (255, 0, 0) and an alias rgb_alias = rgb_red. 
# Print their id() and the result of rgb_red is rgb_alias. 
# Then check whether "0" (as a string) and 
# 0 (as a number) are present in the tuple using in, and write a comment about the results.

rgb_red = (255, 0, 0)
rgb_alias = rgb_red

print("ID:", id(rgb_red), "Result:", rgb_red)
print("ID:", id(rgb_alias), "Result:", rgb_alias)
print("rgb_red is rgb_alias:", rgb_red is rgb_alias)

print('"0" in rgb_red:', "0" in rgb_red)
print("0 in rgb_red:", 0 in rgb_red)

# rgb_red is rgb_alias is True because rgb_alias is an alias referring to the
# exact same tuple object in memory (same id()).
# "0" in rgb_red is False because "0" is a string, whereas 0 in rgb_red is
# True because the tuple stores the integer 0, not the character "0".