# 8. Create an empty set named visited_cities. 
# Ask the user to enter three city names one by one using input() and add each to the set. 
# Print the set, and use not to print a message if the set is still empty.

visited_cities = set()

for _ in range(3):
    city = input("Enter a city name: ").strip()
    visited_cities.add(city)

print("Visited cities:", visited_cities)

if not visited_cities:
    print("The visited_cities set is still empty.")