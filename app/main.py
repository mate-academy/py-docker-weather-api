import os
import requests


def get_weather() -> None:
    API_KEY = os.getenv("API_KEY")

    if not API_KEY:
        raise ValueError("API_KEY environment variable is not set")

    URL = "https://api.weatherapi.com/v1/current.json"

    params = {"key": API_KEY, "q": "Paris"}

    response = requests.get(URL, params=params)
    response.raise_for_status()

    data = response.json()

    city = data["location"]["name"]
    country = data["location"]["country"]
    temperature = data["current"]["temp_c"]
    weather = data["current"]["condition"]["text"]

    print(f"{city}/{country} {temperature} Celsius, {weather}")


if __name__ == "__main__":
    get_weather()
