# 5. Create a dictionary winners = {"Gold": "Neeraj", "Silver": "Arshad", "Bronze": "Jakub"}. 
# Using enumerate() with start=1, print the position, medal and winner in the format "1. Gold - Neeraj".

winners = {"Gold": "Neeraj", "Silver": "Arshad", "Bronze": "Jakub"}

for positon, (medal, winner) in enumerate(winners.items(), start=1):
    print(f"{positon}. {medal} - {winner}")

