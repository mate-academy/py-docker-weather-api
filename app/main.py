import os
import requests


URL = "https://api.weatherapi.com/v1/current.json"

CITY = "Paris"


def get_weather() -> None:

    value = os.getenv("API_KEY")

    if not value:
        raise ValueError("API_KEY is not set")

    params = {
        "key": value,
        "q": CITY
    }

    response = requests.get(URL, params=params, timeout=10)

    response.raise_for_status()

    data = response.json()

    print(data)


if __name__ == "__main__":
    get_weather()
