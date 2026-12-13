# 8. Create a list blocked_users = ["spam01", "fake_acc", "bot123"]. 
# Ask the user for a username and, using not in, print "Access allowed" only if the username is not blocked.

blocked_users = ["spam01", "fake_acc", "bot123"]

take_input = input("Enter your username: ")

if take_input not in blocked_users:
    print("Access allowed")
else:
    print("Access Denied")