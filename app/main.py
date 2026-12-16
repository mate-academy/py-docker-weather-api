import os
import requests

from dotenv import load_dotenv

load_dotenv()

URL = "https://api.weatherapi.com/v1/current.json"
CITY = "Paris"


def get_weather() -> None:
    api_key = os.getenv("API_KEY")

    if not api_key:
        raise RuntimeError("API_KEY environment variable is not set")

    response = requests.get(
        URL,
        params={"key": api_key, "q": CITY},
        timeout=10,
    )
    response.raise_for_status()
    forecast = response.json()

    location = forecast["location"]
    current = forecast["current"]

    print(
        f"Performing request to Weather API for city {CITY}...\n"
        f"{location['name']}/{location['country']} "
        f"{location['localtime']} "
        f"Weather: {current['temp_c']} °C, "
        f"{current['condition']['text']}"
    )


if __name__ == "__main__":
    get_weather()
