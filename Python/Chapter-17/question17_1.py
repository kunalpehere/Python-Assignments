# 1. Create a dictionary 
# bus_routes = {101: "Swargate", 145: "Hinjewadi", 112: "Kothrud", 98: "Hadapsar"}. 
# Print the number of routes, the smallest and largest route number, the sum of all route numbers,
#  and the route numbers in ascending order.

bus_routes = {101: "Swargate", 145: "Hinjewadi", 112: "Kothrud", 98: "Hadapsar"}

print("Number of Bus Routes:", len(bus_routes))
print("Smallest Route Number:",min(bus_routes))
print("Largest Route Number:",max(bus_routes))
print("Sum of all route numbers:",sum(bus_routes))
print("Route Numbers in Ascending Order:",sorted(bus_routes))