# 10. Using the * operator, create a list of 7 zeros to store the daily expenses of a week. 
# Then update the expense for Monday (index 0) to 250 and Sunday (last index) to 600 using indexing, 
# and print the final list.

week = [0] * 7
print(week)

week[0] = 250
week[6] = 600

print(week)