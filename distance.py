import requests
from geocode import get_coordinates

API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjBmNWE4OWMyM2YwMjRmNzdhYTk1MGJjNzRiMDYyZGU0IiwiaCI6Im11cm11cjY0In0="

def get_distance(source_place, destination_place):

    start = get_coordinates(source_place)

    end = get_coordinates(destination_place)

    url = "https://api.openrouteservice.org/v2/directions/driving-car"

    headers = {
        "Authorization": API_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": [
            start,
            end
        ]
    }

    response = requests.post(
        url,
        json=body,
        headers=headers
    )

    data = response.json()

    distance = data["routes"][0]["summary"]["distance"]

    distance_km = round(distance / 1000, 2)

    return distance_km


print(
    get_distance(
        "MS Ramaiah University Bengaluru",
        "MG Road Bengaluru"
    )
)