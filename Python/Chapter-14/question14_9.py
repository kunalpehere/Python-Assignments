# 9. Create a tuple temperatures = (31, 28, 35, 29, 33, 0, 30). 
# Print the number of days, the highest and lowest temperature, and the average temperature. 
# Use all() to check whether every value is non-zero, and print the temperatures in descending order as a tuple.

temperatures = (31, 28, 35, 29, 33, 0, 30)

average_temperature = sum(temperatures) / len(temperatures)
all_non_zero = all(temperatures)
descending_temps = tuple(sorted(temperatures, reverse=True))

print("Number of days:", len(temperatures))
print("Highest Temperature:", max(temperatures))
print("Lowest Temperature:", min(temperatures))
print("Average Temperature:", average_temperature)
print("All non-zero:", all_non_zero)
print("Descending order (tuple):", descending_temps)