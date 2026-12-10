# 3. Create a list notifications = [0, 0, 0, 0]. 
# Use any() to check whether there is at least one new notification. 
# Then change one value to 3 and check again.

notifications = [0, 0, 0, 0]

print(any(notifications)) # False (all elements are falsy: 0)

notifications = [0, 0, 3, 0]

print(any(notifications)) # True (at least one element, 3, is truthy)

