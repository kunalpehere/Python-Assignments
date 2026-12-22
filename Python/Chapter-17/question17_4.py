# 4. Create a dictionary `profile = {"username": "dev_kiran"}`. 
# Using `update()`, add `"followers": 250` and `"posts": 18` in one step. 
# Then use `update()` again to change the followers to `300`. 
# Print the dictionary after each step.

profile = {"username": "dev_kiran"}
print(profile)
profile.update({"followers" : 250, "posts": 18})
print(profile)
profile.update({"followers" : 300})
print(profile)