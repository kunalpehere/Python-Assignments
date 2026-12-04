# 1. Create variables city = "Jaipur", temperature = 34 and humidity = 45.5. 
# Print the sentence "Today in Jaipur the temperature is 34 degrees and humidity is 45.5%" 
# using all four methods: comma separated, f-string, format() and string concatenation.

city = "Jaipur"
temperature = 34
humidity = 45.5

print("Today in", city, "the temperature is", temperature, "degrees and humidity is", str(humidity) + "%")

print(f"Today in {city} the temperature is {temperature} degrees and humidity is {humidity}%")

print("Today in {} the temperature is {} degrees and humidity is {}%".format(city, temperature, humidity))

print("Today in " + city + " the temperature is " + str(temperature) + " degrees and humidity is " + str(humidity) + "%")
