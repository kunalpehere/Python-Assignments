# 6. Create an empty list playlist = []. 
# Add three songs one by one using append(). 
# Then add a song at the beginning using insert(), 
# and add two more songs from another list using extend(). 
# Print the playlist after each step.

playlist = []

playlist.append("LOSER")
playlist.append("DRACULA")
playlist.append("RASPUTIN")
print("After append():", playlist)

playlist.insert(0, "Ishq Jalakar")
print("After insert():", playlist)

another_playlist = ["Galti Se Mistake", "Shubhaarambh", "As It Was"]
playlist.extend(another_playlist)
print("After extend():", playlist)