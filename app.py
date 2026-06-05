from weather import get_weather
print("Hey Buddy: Where do you want to go?")

destination = input("You: ")

print("Hey Buddy: How many passengers are travelling?")

passengers = int(input("You: "))

weather = get_weather()

print("Current Weather:", weather)

if weather == "Rain":
    print("Hey Buddy: Recommended Ride = Cab")

elif passengers == 1:
    print("Hey Buddy: Recommended Ride = Bike")

elif passengers <= 3:
    print("Hey Buddy: Recommended Ride = Auto")

else:
    print("Hey Buddy: Recommended Ride = Cab")