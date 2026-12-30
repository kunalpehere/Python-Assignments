# 3. Write a lambda function that takes a price and a discount percent and returns the final
# price after the discount. Print the result for (1200, 10) and (499, 20).

final_price = lambda price, discount: price * (1 - discount/100)

print("First Product Final Price:",final_price(price=1200, discount=10))
print("Second Product Final Price:",final_price(price=499, discount=20))