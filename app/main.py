import os

import requests


def get_weather() -> None:
    API_KEY = os.getenv("API_KEY")

    if not API_KEY:
        raise ValueError("API_KEY is not set")

    URL = "https://api.weatherapi.com/v1/current.json"
    CITY = "Paris"

    params = {
        "key": API_KEY,
        "q": f"{CITY}",
    }

    print(f"Performing request to Weather API for city {CITY} ...")

    response = requests.get(URL, params=params, timeout=10)
    response.raise_for_status()

    weather = response.json()

    city = weather["location"]["name"]
    country = weather["location"]["country"]
    date = weather["current"]["last_updated"]
    temperature = weather["current"]["temp_c"]
    condition = weather["current"]["condition"]["text"]

    print(
        f"{city}/{country} {date} "
        f"Weather: {temperature} Celsius, {condition}"
    )


if __name__ == "__main__":
    get_weather()
