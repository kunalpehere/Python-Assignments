# 9. A bank gives a loan only if all these conditions are true: age is 21 or above, 
# monthly salary is 25000 or above, and the user already has a bank account ("yes"). 
# Ask the user for these three details and use all() to print whether the loan is approved.

age = int(input("Enter your age: "))
monthly_salary = int(input("Enter your monthly salary: "))
bank_account = input("Do you have a bank account? (yes/no): ")

result = all((age >= 21, monthly_salary >= 25000, bank_account.strip().lower() == "yes"))
print(result)

if result:
    print("Your Loan is approved")
else:
    print("Your Loan is rejected")