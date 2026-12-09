# 8. Ask the user to enter the price of a product. 
# Using a conditional expression, 
# store the discount in a variable: 10% if the price is above 1000, 
# otherwise 0. Print the final price after the discount.

product_price = int(input("Enter the price of product: "))

discount = 10 if product_price > 1000 else 0
final_product_price = product_price - (product_price * discount/100)

print(f"Final Product Price is: {final_product_price}")