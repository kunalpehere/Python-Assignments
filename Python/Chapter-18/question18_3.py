# 3. Create a list `emails = ["ravi@gmail.com", "neha@yahoo.com", "amit@gmail.com", "sara@outlook.com", "jay@yahoo.com"]`. 
# Using set comprehension and `split("@")`, create a set of unique email domains (for example `"gmail.com"`).

emails = ["ravi@gmail.com", "neha@yahoo.com", "amit@gmail.com", "sara@outlook.com", "jay@yahoo.com"]

unique_domains = {email.split("@")[1] for email in emails}
print(unique_domains)