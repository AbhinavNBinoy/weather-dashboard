import requests
from pprint import pprint

# Step 1: turn a city name into coordinates
geo_url = "https://geocoding-api.open-meteo.com/v1/search"
geo_response = requests.get(geo_url, params={"name": "Chennai", "count": 1}, timeout=10)

print("Status code:", geo_response.status_code)

geo_data = geo_response.json()

place = geo_data["results"][0]
lat = place["latitude"]
lon = place["longitude"]
print(place["name"], lat, lon)
weather_url = "https://api.open-meteo.com/v1/forecast"
weather_response = requests.get(
    weather_url,
    params={
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,wind_speed_10m,relative_humidity_2m",
    },
    timeout=10,
)
weather = weather_response.json()
pprint(weather)
print("Temperature:", weather["current"]["temperature_2m"], "°C")