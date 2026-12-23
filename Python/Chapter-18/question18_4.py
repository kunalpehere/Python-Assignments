# 4. Using dictionary comprehension, create a dictionary where the 
# keys are numbers from 1 to 10 and 
# the values are their cubes, only for odd numbers.

odd_cubes = {n:n ** 3 for n in range(1, 11) if n % 2 != 0}
print(odd_cubes)