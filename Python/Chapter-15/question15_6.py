# 6. Create the string sentence = "she sells sea shells". 
# Convert it into a set to find the unique characters. 
# Then convert sentence.split() into a set to find the unique words. Print both.

sentence = "she sells sea shells"

unique_chars = set(sentence)
unique_words = set(sentence.split())

print("Unique characters:", unique_chars)
print("Unique words:", unique_words)