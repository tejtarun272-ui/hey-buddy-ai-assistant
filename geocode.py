import requests

API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjBmNWE4OWMyM2YwMjRmNzdhYTk1MGJjNzRiMDYyZGU0IiwiaCI6Im11cm11cjY0In0="

def get_coordinates(place):

    url = "https://api.openrouteservice.org/geocode/search"

    params = {
        "api_key": API_KEY,
        "text": place,
        "size": 1
    }

    response = requests.get(url, params=params)

    data = response.json()

    coordinates = data["features"][0]["geometry"]["coordinates"]

    return coordinates


print(get_coordinates("MG Road Bengaluru"))
print(get_coordinates("Kempegowda Airport Bengaluru"))
print(get_coordinates("MS Ramaiah University Bengaluru"))