# 5. Create a dictionary `order = {"item": "Shoes", "size": 9, "color": "black", "coupon": "SAVE10"}`. 
# Remove the coupon using `pop()` and print the removed value. 
# Then remove the last pair using `popitem()` and print what was removed. 
# Finally, clear the dictionary and print it.

order = {"item": "Shoes", "size": 9, "color": "black", "coupon": "SAVE10"}

order = {"item": "Shoes", "size": 9, "color": "black", "coupon": "SAVE10"}

removed_coupon = order.pop("coupon")
print("Removed coupon value:", removed_coupon)

removed_last_pair = order.popitem()
print("Removed last pair:", removed_last_pair)

order.clear()
print("After clear():", order)