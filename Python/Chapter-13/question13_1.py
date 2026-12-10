# 1. Create a list daily_steps = [4500, 8200, 6100, 10300, 7600, 3900, 9100]. 
# Print the total steps of the week, the highest and lowest steps, and the average steps per day 
# using len(), max(), min() and sum().

daily_steps = [4500, 8200, 6100, 10300, 7600, 3900, 9100]

total_steps = sum(daily_steps)
average_steps = total_steps / len(daily_steps)

print("Total steps of the week is:", total_steps)
print("Highest steps:", max(daily_steps))
print("Lowest steps:", min(daily_steps))
print("Average steps per day:", average_steps)