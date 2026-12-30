# 8. Create a list marks = [45, 78, 32, 90, 61]. Use map() with a lambda function to create a
# list of "Pass" or "Fail" for each mark (40 or above is Pass).

marks = [45, 78, 32, 90, 61]

pass_or_fail = list(map(lambda m: "Pass" if m >= 40 else "Fail", marks))
print(pass_or_fail)