import os
import sys
import requests


WEATHER_API_URL = "https://api.weatherapi.com/v1/current.json"
CITY_NAME = "Paris"


def get_weather() -> None:
    api_key = os.getenv("API_KEY")
    if not api_key:
        print(
            "Error: API_KEY environment variable is not set.",
            file=sys.stderr,
        )
        sys.exit(1)

    print(f"Performing request to Weather API for city {CITY_NAME}...")

    request_params = {
        "key": api_key,
        "q": CITY_NAME,
        "aqi": "no",
    }

    try:
        api_response = requests.get(
            WEATHER_API_URL,
            params=request_params,
            timeout=10,
        )
        api_response.raise_for_status()
        weather_payload = api_response.json()
    except requests.RequestException as error:
        print(f"Failed to fetch weather data: {error}", file=sys.stderr)
        sys.exit(1)

    location_data = weather_payload.get("location", {})
    current_data = weather_payload.get("current", {})
    condition_data = current_data.get("condition", {})

    city = location_data.get("name", CITY_NAME)
    country = location_data.get("country", "")
    local_time = location_data.get("localtime", "")
    temperature_c = current_data.get("temp_c")
    condition_text = condition_data.get("text", "")

    print(
        f"{city}/{country} {local_time} "
        f"Weather: {temperature_c} Celsius, {condition_text}"
    )


if __name__ == "__main__":
    get_weather()
