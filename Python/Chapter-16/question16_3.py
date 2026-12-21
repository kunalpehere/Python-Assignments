# 3. Create a dictionary contact = {"name": "akshay", "phone": "9822001122"}. 
# Ask the user to enter a key name. If the key exists (check using in), print its value, otherwise print "Key not found".

contact = {"name": "akshay", "phone": "9822001122"}

Enter_key = input("Enter your key name:").strip()

if Enter_key in contact:
    print(contact[Enter_key])
else:
    print("Key not found")