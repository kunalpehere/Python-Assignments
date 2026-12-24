# 7. Write a function `calculate_interest(principal, rate=8, years=1)` that returns the simple interest using 
# `(principal × rate × years) / 100`. 
# Call it with only the principal, with principal and years using keyword arguments, and with all three values.

def calculate_interest(principal, rate=8, years=1):
    return (principal * rate * years) / 100


# 1. Only principal -> uses default rate=8 and years=1
print("Only principal:", calculate_interest(1000))

# 2. Principal and years (using keyword argument for years) -> uses default rate=8
print("Principal and years:", calculate_interest(1000, years=2))

# 3. All three values
print("All three arguments:", calculate_interest(1000, 10, 3)) 