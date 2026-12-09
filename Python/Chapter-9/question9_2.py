# 2. Ask the user to enter their username and password. 
# Print "Login successful" only if the username is "admin" and the password is "Admin@2026", 
# otherwise print "Invalid credentials".

username = input("Enter your username: ")
password = input("Enter your password: ")

if username == "admin" and password == "Admin@2026":
    print("Login Successful")
else:
    print("Invalid credentials")
