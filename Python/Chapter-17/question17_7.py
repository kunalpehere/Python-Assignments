# 7. Create a list `temperatures_c = [0, 12, 25, 37, 100]`. 
# Using list comprehension, convert each value into Fahrenheit using the formula `(c × 9/5) + 32` and print the new list.

temperatures_c = [0, 12, 25, 37, 100]

temperatures_f = [(i * 9/5) + 32 for i in temperatures_c]
print(temperatures_f)