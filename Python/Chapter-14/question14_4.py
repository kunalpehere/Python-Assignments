# 4. Using the seasons tuple from Q3, 
# print every season using a while loop with an index variable, 
# and then using a for loop.

seasons = ("Summer", "Monsoon", "Autumn", "Winter", "Spring")

print("Using While Loop:")
i = 0
while (i < len(seasons)):
    print(seasons[i])
    i = i + 1

print("Using For Loop:")
for j in seasons:
    print(j)