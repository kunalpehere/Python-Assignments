# 8. Create a list of subjects ["Physics", "Chemistry", "Biology"]. 
# Using a for loop, create a dictionary where each subject is a key and the starting marks are 0. 
# Then do the same for roll numbers 1 to 5 using range(), with the default value "Absent".

subjects = ["Physics", "Chemistry", "Biology"]

dict_subjects = {}
for subject in subjects:
    dict_subjects[subject] = 0

attendance = {}
for roll_no in range(1, 6):
    attendance[roll_no] = "Absent"

print("Subjects:", dict_subjects)
print("Attendance:", attendance)