# 6. Create a list celsius = [0, 25, 37, 100]. Write a normal function to_fahrenheit(c) and
# use map() to convert all the values into Fahrenheit using (c × 9/5) + 32. 
# Print the result as a list.

celsius = [0, 25, 37, 100]

def to_fahrenheit(c):
    return (c * 9/5) + 32

result = list(map(to_fahrenheit, celsius))
print(result)