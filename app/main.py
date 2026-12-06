import os
import requests


URL = "https://api.weatherapi.com/v1/current.json"
CITY = "Paris"


def get_weather() -> None:
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise ValueError("API_KEY environment variable is not set")
    print(f"Performing request to Weather API for city {CITY}...")
    response = requests.get(
        URL,
        params={"key": api_key, "q": CITY},
        timeout=10,
    )
    response.raise_for_status()
    weather_data = response.json()
    location = weather_data["location"]
    current = weather_data["current"]

    city_name = location["name"]
    country = location["country"]
    localtime = location["localtime"]
    temp_c = current["temp_c"]
    condition = current["condition"]["text"]

    print(
        f"{city_name}/{country} {localtime} "
        f"Weather: {temp_c} Celsius, {condition}"
    )


if __name__ == "__main__":
    get_weather()
