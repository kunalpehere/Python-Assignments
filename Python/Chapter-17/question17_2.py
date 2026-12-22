# 2. Using the `bus_routes` dictionary from Q1, use a `for` loop with `sorted()` 
# to print each route number and its destination in ascending order of route number. 
# Then print them in reverse order using `reversed()`.

bus_routes = {101: "Swargate", 145: "Hinjewadi", 112: "Kothrud", 98: "Hadapsar"}

print("Ascending Order")
for route in sorted(bus_routes):
    print(f"Route {route}: {bus_routes[route]}")

print("Descending Order")
for route in reversed(sorted(bus_routes)):
    print(f"Route {route}: {bus_routes[route]}")