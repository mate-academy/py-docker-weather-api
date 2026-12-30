import os
import sys

import requests

URL = "https://api.weatherapi.com/v1/current.json"
CITY = "Paris"
TIMEOUT = 10


def get_weather() -> None:
    api_key = os.environ.get("API_KEY")
    if not api_key:
        sys.exit("Error: the API_KEY environment variable is not set.")

    print(f"Performing request to Weather API for city {CITY}...")

    try:
        response = requests.get(
            URL, params={"key": api_key, "q": CITY}, timeout=TIMEOUT
        )
        response.raise_for_status()
    except requests.HTTPError:
        sys.exit(f"Error: Weather API returned {response.status_code}.")
    except requests.RequestException as error:
        # The message of the exception may contain the URL with the API key
        sys.exit(f"Error: request failed ({type(error).__name__}).")

    data = response.json()
    location = data["location"]
    current = data["current"]

    print(
        f"{location['name']}/{location['country']} "
        f"{location['localtime']} "
        f"Weather: {current['temp_c']} Celsius, "
        f"{current['condition']['text']}"
    )


if __name__ == "__main__":
    get_weather()
