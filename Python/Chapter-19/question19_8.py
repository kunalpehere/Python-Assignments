# 8. Write a function `check_even(num)` that returns `True` if the number is even and `False` otherwise. 
# Use it inside a for loop to print whether each number from 1 to 6 is even or odd.

def check_even(num):
    if num % 2 == 0:
        return True
    else:
        return False

for i in range(1, 7):
    if check_even(i):
        print(f"{i} is Even")
    else:
        print(f"{i} is odd")