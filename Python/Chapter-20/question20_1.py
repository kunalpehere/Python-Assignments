# 1. Write a normal function rectangle_area(length, breadth) that returns the area. 
# Then write the same logic as a lambda function and print the result for length 8 and breadth 5 using both.

def rectangle_area(length, breadth):
    return length * breadth

rectangle_area_lambda = lambda length, breadth: length * breadth

print("Normal Function:",rectangle_area(length=8, breadth=5))
print("Lambda Function:",rectangle_area_lambda(length=8, breadth=5))
