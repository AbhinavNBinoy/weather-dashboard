import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
TIMEOUT = 10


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