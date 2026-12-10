# 4. Create a list subject_marks = [67, 82, 0, 74, 90]. 
# Use all() to check whether the student has scored more than 0 in every subject, 
# and print an appropriate message.

subject_marks = [67, 82, 0, 74, 90]

scored_above_zero_in_all = all(mark > 0 for mark in subject_marks)

if scored_above_zero_in_all:
    print("The student scored more than 0 in every subject.")
else:
    print("The student did not score more than 0 in every subject.")