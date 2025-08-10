import os
import requests

WEATHER_TRANSLATIONS = {
    "scattered clouds": "vereinzelte Wolken",
    "overcast clouds": "bewölkt",
    "clear sky": "klarer Himmel",
    "few clouds": "ein paar Wolken",
    "broken clouds": "aufgelockerte Bewölkung",
    "shower rain": "Regenschauer",
    "rain": "Regen",
    "thunderstorm": "Gewitter",
    "snow": "Schnee",
    "mist": "Nebel"
}

def get_weather(city):
    api_key = os.environ.get('OPEN_WEATHER_MAP_API_KEY')
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(base_url)
        response.raise_for_status()
        data = response.json()
        description = data['weather'][0]['description']
        temp = data['main']['temp']
        return description, temp
    except Exception as e:
        print(f"Error fetching weather: {e}")
        return None, None
