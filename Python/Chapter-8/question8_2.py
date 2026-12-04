# 2. Ask the user to enter a product name, its price and the quantity. 
# Using an f-string, 
# print a bill line in the format: "<product> x <quantity> = Rs. <total>".

product_name = input("Enter your product name: ")
product_price = float(input("Enter your product price: "))
product_quantity = int(input("Enter your product quantity: "))

total = product_price * product_quantity

print(f"{product_name} x {product_quantity} = Rs. {total}")
