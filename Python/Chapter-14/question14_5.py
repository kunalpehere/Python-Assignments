# 5. Create a tuple toppers = ("Isha", "Rohan", "Fatima"). 
# Using enumerate() with start=1, 
# print the rank and name in the format "Rank 1: Isha".

toppers = ("Isha", "Rohan", "Fatima")

for i, v in enumerate(toppers, start=1):
    print(f"Rank {i}: {v}")