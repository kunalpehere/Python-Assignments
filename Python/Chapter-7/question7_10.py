# 10. Ask the user to enter marks for three subjects as integers. 
# Print the total and the average marks, each on a new line, 
# using a single print() statement with the sep parameter.

Subject1 = input("Enter your English Subject Marks: ")
Subject2 = input("Enter your Hindi Subject Marks: ")
Subject3 = input("Enter your Marathi Subject Marks: ")

English_marks = int(Subject1)
Hindi_marks = int(Subject2)
Marathi_marks = int(Subject3)

Total_Marks = English_marks + Hindi_marks + Marathi_marks
Average_Marks = Total_Marks / 3

print(f"Total Marks is: {Total_Marks}", f"Average Marks is: {Average_Marks}", sep="\n")