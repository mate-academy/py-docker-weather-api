import requests
import os


API_KEY = os.environ.get("API_KEY")
URL = "https://api.weatherapi.com/v1/current.json"
FILTERING = "Paris"


def get_weather() -> None:
    if not API_KEY:
        raise RuntimeError("API_KEY environment variable is not set")

    print(f"Performing request to Weather API for city {FILTERING}...")

    response = requests.get(
        URL,
        params={"key": API_KEY, "q": FILTERING},
        timeout=10,
    )
    response.raise_for_status()
    weather = response.json()

    location = weather["location"]
    current = weather["current"]

    print(
        f"{location['name']}/{location['country']} "
        f"{location['localtime']} "
        f"Weather: {current['temp_c']} Celsius, "
        f"{current['condition']['text']}"
    )


if __name__ == "__main__":
    get_weather()
