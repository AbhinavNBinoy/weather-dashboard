from datetime import datetime
import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
TIMEOUT = 10
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Fog",
    51: "Light drizzle",
    53: "Drizzle",
    55: "Heavy drizzle",
    61: "Light rain",
    63: "Rain",
    65: "Heavy rain",
    71: "Light snow",
    73: "Snow",
    75: "Heavy snow",
    80: "Rain showers",
    81: "Rain showers",
    82: "Heavy rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with hail",
    99: "Thunderstorm with hail",
}


class WeatherError(Exception):
    """Raised when weather data can't be fetched."""


def get_coordinates(city):
    """Return the location for a city name, or None if it isn't found."""
    try:
        response = requests.get(
            GEOCODING_URL,
            params={"name": city, "count": 1},
            timeout=TIMEOUT,
        )
        response.raise_for_status()
    except requests.RequestException as exc:
        raise WeatherError("Couldn't reach the weather service. Try again later.") from exc

    results = response.json().get("results")
    if not results:
        return None

    place = results[0]
    return {
        "name": place["name"],
        "country": place.get("country", ""),
        "latitude": place["latitude"],
        "longitude": place["longitude"],
    }
def describe(code):
    """Turn a weather code into readable text."""
    return WEATHER_CODES.get(code, "Unknown")


def get_weather(location):
    """Fetch current weather and a 5-day forecast for a location dictionary."""
    try:
        response = requests.get(
            FORECAST_URL,
            params={
                "latitude": location["latitude"],
                "longitude": location["longitude"],
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
                "daily": "weather_code,temperature_2m_max",
                "timezone": "auto",
                "forecast_days": 5,
            },
            timeout=TIMEOUT,
        )
        response.raise_for_status()
        raw = response.json()
    except requests.RequestException as exc:
        raise WeatherError("Couldn't reach the weather service. Try again later.") from exc

    try:
        current = raw["current"]
        daily = raw["daily"]

        forecast = []
        for date, code, high in zip(
            daily["time"], daily["weather_code"], daily["temperature_2m_max"]
        ):
            day_name = datetime.strptime(date, "%Y-%m-%d").strftime("%a")
            forecast.append(
                {"day": day_name, "temp": round(high), "condition": describe(code)}
            )

        return {
            "city": location["name"],
            "country": location["country"],
            "temp": round(current["temperature_2m"]),
            "condition": describe(current["weather_code"]),
            "humidity": current["relative_humidity_2m"],
            "wind": round(current["wind_speed_10m"]),
            "feels_like": round(current["apparent_temperature"]),
            "forecast": forecast,
        }
    except (KeyError, TypeError, ValueError) as exc:
        raise WeatherError("The weather service sent back data we couldn't read.") from exc