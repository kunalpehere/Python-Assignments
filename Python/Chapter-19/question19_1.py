# 1. Write a function `calculate_area(length, breadth)` that returns the area of a rectangle. 
# Ask the user to enter the length and breadth, call the function and print the result.
length = int(input("Enter the Length of Rectange: "))
breadth = int(input("Enter the Breadth of Rectange: "))

def calculate_area(length, breadth):
    area_of_rectange = length * breadth
    return area_of_rectange

area = calculate_area(length, breadth)
print("Area of rectangle:", area)