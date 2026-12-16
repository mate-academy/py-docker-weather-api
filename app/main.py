import os
import requests

API_URL = "https://api.weatherapi.com/v1/forecast.json"
CITY = "Paris"


def get_weather() -> None:
    api_key = os.environ.get("API_KEY")
    if not api_key:
        raise ValueError("API_KEY environment variable is not set")

    response = requests.get(
        API_URL,
        params={"key": api_key, "q": CITY},
    )
    response.raise_for_status()
    data = response.json()

    location = data["location"]
    current = data["current"]
    print(
        f"Performing request to Weather API for city {CITY}...\n"
        f"{location['name']}/{location['country']} "
        f"{location['localtime']} Weather: "
        f"{current['temp_c']} Celsius, {current['condition']['text']}"
    )


if __name__ == "__main__":
    get_weather()
