import os

import requests

URL = "https://api.weatherapi.com/v1/current.json"
CITY = "Paris"


def get_weather() -> None:
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise RuntimeError("API_KEY environment variable is required")

    print(f"Performing request to Weather API for city {CITY}...")
    res = requests.get(
        URL,
        params={"key": api_key, "q": CITY},
        timeout=10,
    )

    res.raise_for_status()
    weather = res.json()

    print(
        f"{weather['location']['name']}/"
        f"{weather['location']['country']} "
        f"{weather['location']['localtime']} "
        f"Weather: {weather['current']['temp_c']} Celsius, "
        f"{weather['current']['condition']['text']}"
    )


if __name__ == "__main__":
    get_weather()
