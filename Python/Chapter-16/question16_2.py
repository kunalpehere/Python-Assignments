# 2. Create a dictionary exam_result where "maths" and "science" both have the value 88 and "english" has 75. 
# Then add "maths" again with a new value 95 while creating the dictionary. 
# Print it and write a comment explaining which value of "maths" was kept.

exam_result = {
    "maths": 88,
    "science": 88,
    "english": 75,
    "maths": 95,
}

print(exam_result)

# The kept value for "maths" is 95.
# Reason: Dictionary keys must be unique. Defining "maths" a second time in the
# literal overwrites the earlier value (88) with the latest value (95), while
# keeping "maths" at its original insertion position.