import os
import sys

import requests

URL = "https://api.weatherapi.com/v1/current.json"
CITY = "Paris"
TIMEOUT_SECONDS = 10


def get_weather() -> None:
    api_key = os.environ.get("API_KEY")
    if not api_key:
        sys.exit("API_KEY environment variable is not set")

    print(f"Performing request to Weather API for city {CITY}...")

    # Exception messages contain the full URL, including the API key,
    # so only the exception type is printed.
    try:
        response = requests.get(
            URL,
            params={"key": api_key, "q": CITY},
            timeout=TIMEOUT_SECONDS,
        )
        data = response.json()
    except requests.RequestException as error:
        sys.exit(f"Request to Weather API failed: {type(error).__name__}")

    if not response.ok:
        message = data.get("error", {}).get("message", "unknown error")
        sys.exit(f"Weather API error {response.status_code}: {message}")

    location = data["location"]
    current = data["current"]
    print(
        f"{location['name']}/{location['country']} {location['localtime']} "
        f"Weather: {current['temp_c']} Celsius, "
        f"{current['condition']['text']}"
    )


if __name__ == "__main__":
    get_weather()
