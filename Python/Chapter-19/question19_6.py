# 6. Write a function `order_coffee(size="Medium", sugar=1)` that prints `"Your coffee with spoon(s) of sugar is ready"`. 
# Call it in four ways: with no arguments, with only size, with only sugar using a keyword argument, and with both values.

def order_coffee(size="Medium", sugar=1):
    print(f"Your {size} coffee with {sugar} spoon(s) of sugar is ready")


# 1. No arguments -> uses default size="Medium" and sugar=1
order_coffee()

# 2. Only size -> uses given size, default sugar=1
order_coffee("Large")

# 3. Only sugar using a keyword argument -> uses default size="Medium", sugar=2
order_coffee(sugar=2)

# 4. Both values -> uses given size and sugar
order_coffee("Small", 0)