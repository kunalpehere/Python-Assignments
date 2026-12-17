# 7. Create a set original = {"red", "green"}. 
# Create an alias using = and a clone using copy(). 
# Add "blue" to the alias and "yellow" to the clone. 
# Print all three sets and write a comment explaining the result.

original = {"red", "green"}

fake = original        # Alias (same memory address as original)
fake1 = original.copy()  # Clone (separate memory address)

fake.add("blue")
fake1.add("yellow")

print(original)  # Includes 'blue' (from alias 'fake'), not 'yellow'
print(fake)      # Same set object as original
print(fake1)     # Includes 'yellow', not 'blue'

# 'fake' is an alias of 'original', so adding "blue" to 'fake' mutates the 
# shared set seen by both 'original' and 'fake'. 
# 'fake1' is a clone (separate copy), 
# so adding "yellow" to 'fake1' does not affect 'original' or 'fake'.