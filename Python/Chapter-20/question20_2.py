# 2. Write a lambda function that takes a number and returns "Positive", "Negative" or "Zero".
#    Print the result for 15, -4 and 0.
#    (Hint: use a conditional expression inside the lambda.)

number_type = lambda n: "Positive" if n > 0 else ("Negative" if n < 0 else "Zero")

print(number_type(15))
print(number_type(-4))
print(number_type(0))