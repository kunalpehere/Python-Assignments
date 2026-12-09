# 5. Ask the user to enter their marks in Maths and Science. 
# Print "Selected for Science Olympiad" only if both marks are 80 or above. 
# Otherwise print "Not selected".

Maths_marks = int(input("Enter your marks in Maths: "))
Science_marks = int(input("Enter your marks in Science: "))

if (Maths_marks >= 80 and Science_marks >= 80):
    print("Selected for Science Olympiad")
else:
    print("Not Selected")