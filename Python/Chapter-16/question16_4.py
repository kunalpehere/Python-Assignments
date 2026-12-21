# 4. Create a dictionary fuel_prices = {"petrol": 105, "diesel": 92, "cng": 89}. 
# Using a for loop with items(), print each fuel and its price. 
# Then print only the fuel names using keys() and only the prices using values().

fuel_prices = {"petrol": 105, "diesel": 92, "cng": 89}

print("Fuel and it's prices:")

for fuel, price in fuel_prices.items():
    print(f"{fuel}: {price}")

print("Fuel name (keys): ", list(fuel_prices.keys()))
print("Fuel name (values): ", list(fuel_prices.values()))