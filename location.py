import requests

def get_current_location():

    response = requests.get("https://ipinfo.io/json")

    data = response.json()

    city = data["city"]

    print("Current City:", city)

    return city

print(get_current_location())