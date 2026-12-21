# 6. Create an empty dictionary phone_book. 
# Add three contacts one by one using square brackets. 
# Print the id() of the dictionary after each addition, 
# then update one contact's number and print the dictionary and its id() again.

phone_book = {}
print("Initial ID:", id(phone_book))

phone_book["Kunal"] = "9011135654"
print(phone_book, "id:", id(phone_book))

phone_book["Aditya"] = "7020361751"
print(phone_book, "id:", id(phone_book))

phone_book["Papa"] = "9225986132"
print(phone_book, "id:", id(phone_book))

phone_book["Kunal"] = "7020361751"
print("Updates:", phone_book, "id:", id(phone_book))
