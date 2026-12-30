# 4. Write a lambda function that takes a first name and a last name and returns the full name in title case. 
# Print the result for ("sachin", "tendulkar").

full_name = lambda first_name, last_name: first_name.title() + " " + last_name.title()

print("Full Name:", full_name(first_name="sachin", last_name="tendulkar"))