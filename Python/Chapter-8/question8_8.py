"""
8. Ask the user to enter their marks out of 100. Using an if-elif-else block, print the grade:
   90 and above → Grade A
   75 to 89 → Grade B
   50 to 74 → Grade C
   below 50 → Fail
"""

Enter_marks = input("Enter your marks out of 100: ")
marks = int(Enter_marks)

if (marks >= 90):
    print("Grade A")
elif (marks >= 75):
    print("Grade B")
elif (marks >= 50):
    print("Grade C")
else:
    print("Grade Fail")
   