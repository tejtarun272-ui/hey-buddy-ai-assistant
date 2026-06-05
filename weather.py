from config import API_KEY
import requests

def get_weather():

    city = "Bangalore"

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

    response = requests.get(url)

    data = response.json()

    weather = data["weather"][0]["main"]

    return weather