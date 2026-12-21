"""Fetch and print the current weather for Paris."""

import os

import requests


WEATHER_API_URL = "https://api.weatherapi.com/v1/current.json"
CITY = "Paris"
API_KEY_ENV_VAR = "API_KEY"
API_KEY_PARAMETER = "key"
CITY_PARAMETER = "q"
LOCATION_KEY = "location"
CURRENT_WEATHER_KEY = "current"
NAME_KEY = "name"
COUNTRY_KEY = "country"
LOCAL_TIME_KEY = "localtime"
TEMPERATURE_KEY = "temp_c"
CONDITION_KEY = "condition"
CONDITION_TEXT_KEY = "text"


def get_weather() -> None:
    """Request and print the current weather for Paris."""
    api_key = os.environ.get(API_KEY_ENV_VAR)
    parameters = {
        API_KEY_PARAMETER: api_key,
        CITY_PARAMETER: CITY,
    }
    print(f"Performing request to Weather API for city {CITY}...")
    response = requests.get(WEATHER_API_URL, params=parameters, timeout=10)
    response.raise_for_status()
    weather_data = response.json()
    location = weather_data[LOCATION_KEY]
    current_weather = weather_data[CURRENT_WEATHER_KEY]
    condition = current_weather[CONDITION_KEY]
    print(
        f"{location[NAME_KEY]}/{location[COUNTRY_KEY]} "
        f"{location[LOCAL_TIME_KEY]} Weather: "
        f"{current_weather[TEMPERATURE_KEY]} Celsius, "
        f"{condition[CONDITION_TEXT_KEY]}"
    )


if __name__ == "__main__":
    get_weather()
