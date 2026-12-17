import os
import sys

import requests

URL = "https://api.weatherapi.com/v1/current.json"
CITY = "Paris"


def get_weather() -> None:
    api_key = os.getenv("API_KEY")
    if not api_key:
        sys.exit("Error: API_KEY environment variable is not set")

    try:
        response = requests.get(
            URL, params={"key": api_key, "q": CITY}, timeout=10
        )
        response.raise_for_status()
    except requests.RequestException as error:
        # The error text contains the URL with the key, so print only its type
        sys.exit(f"Error: request failed ({type(error).__name__})")

    data = response.json()
    location = data["location"]
    current = data["current"]

    print(
        f"{location['name']}, {location['country']} "
        f"({location['localtime']}): {current['temp_c']}°C, "
        f"{current['condition']['text']}"
    )


if __name__ == "__main__":
    get_weather()
