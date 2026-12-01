# 7. Ask the user to enter the length and breadth of a rectangle as integers. 
# Print the area and the perimeter of the rectangle.

one = input("Enter the length of rectangle: ")
two = input("Enter the breadth of rectangle: ")

length = int(one)
breadth = int(two)

print("Area of rectangle is: ", length * breadth)
print("Perimeter of rectangle is: ", 2 * (length + breadth))