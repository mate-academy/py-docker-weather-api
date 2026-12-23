import os
import sys

import requests

URL = "https://api.weatherapi.com/v1/current.json"
FILTERING = "Paris"
TIMEOUT_SECONDS = 10


def get_weather() -> None:
    api_key = os.environ.get("API_KEY")
    if not api_key:
        sys.exit("API_KEY is not set. Run: docker run -e API_KEY=... image")

    print(f"Performing request to Weather API for city {FILTERING}...")

    try:
        response = requests.get(
            URL,
            params={"key": api_key, "q": FILTERING},
            timeout=TIMEOUT_SECONDS,
        )
    except requests.RequestException:
        sys.exit("Could not connect to Weather API.")

    try:
        data = response.json()
    except ValueError:
        sys.exit("Weather API returned an invalid response.")

    if response.status_code != 200:
        message = data.get("error", {}).get("message", "Unknown error")
        sys.exit(f"Weather API error {response.status_code}: {message}")

    location = data["location"]
    current = data["current"]
    city = location["name"]
    country = location["country"]
    local_time = location["localtime"]
    temperature = current["temp_c"]
    condition = current["condition"]["text"]

    print(
        f"{city}/{country} {local_time} "
        f"Weather: {temperature} Celsius, {condition}"
    )


if __name__ == "__main__":
    get_weather()
