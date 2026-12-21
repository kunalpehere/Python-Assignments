# 9. Create a dictionary settings = {"theme": "dark", "font_size": 14}. 
# Create an alias user_settings = settings and a clone backup = settings.copy(). 
# Change the theme to "light" using user_settings. 
# Print all three dictionaries, and print the result of settings is user_settings, settings is backup and settings == backup.

settings = {"theme": "dark", "font_size": 14}

user_settings = settings
backup = settings.copy()

user_settings["theme"] = "light"

print("settings:", settings)
print("user_settings:", user_settings)
print("backup:", backup)

print("settings is user_settings:", settings is user_settings)
print("settings is backup:", settings is backup)
print("settings == backup:", settings == backup)