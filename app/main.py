import os
import requests


URL = "https://api.weatherapi.com/v1/current.json"
CITY = "Paris"


def get_weather() -> None:
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise SystemExit("API_KEY not set")

    response = requests.get(
        URL,
        params={"key": api_key, "q": CITY},
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()

    location = data["location"]
    current = data["current"]

    print(
        f"{location['name']}, {location['country']} "
        f"{location['localtime']} "
        f"{current['temp_c']}°C, {current['condition']['text']}"
    )


if __name__ == "__main__":
    get_weather()
