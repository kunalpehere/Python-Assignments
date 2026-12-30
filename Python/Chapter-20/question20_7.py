# 7. Create a list cities = ["pune", "nagpur", "goa", "delhi"]. Use map() with a lambda
#    function to create a list containing the length of each city name.

cities = ["pune", "nagpur", "goa", "delhi"]

city_lengths = list(map(lambda city: len(city), cities))
print(city_lengths)