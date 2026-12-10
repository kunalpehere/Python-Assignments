# 5. Using the months list from Q4, try to print months[6] and months[-7]. 
# Write a comment about the error and why it occurs.

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

print(months[6])
# IndexError: list index out of range
# The list has 6 elements, so valid positive indices are 0 to 5; index 6 is past the end of the list.

print(months[-7])
# IndexError: list index out of range
# Valid negative indices for a 6-element list are -1 to -6; index -7 goes beyond the first element.