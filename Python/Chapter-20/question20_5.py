# 5. Write a lambda function that returns True if a year is a leap year and False otherwise.
# Print the result for 2024, 2025 and 1900.
# (Hint: a leap year is divisible by 4 and not by 100, or divisible by 400.)

leap_year = lambda year: (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

print("2024 is Leap Year:", leap_year(year=2024))
print("2025 is Leap Year:", leap_year(year=2025))
print("1900 is Leap Year:", leap_year(year=1900))

