import os
import requests

from dotenv import load_dotenv

load_dotenv()


def get_weather() -> None:
    city = os.getenv("FORECAST_CITY", "Paris")
    api_key = os.getenv.get("FORECAST_API_KEY")
    url = os.getenv("FORECAST_URL")

    if not api_key:
        raise RuntimeError("FORECAST_API_KEY environment variable is not set")

    response = requests.get(
        url,
        params={"key": api_key, "q": city},
        timeout=10,
    )
    response.raise_for_status()
    forecast = response.json()

    location = forecast["location"]
    current = forecast["current"]

    print(
        f"{location['name']}/{location['country']}"
        f"Weather: {current['temp_c']} °C"
        f"Condition: {current['condition']['text']}"
    )


if __name__ == "__main__":
    get_weather()
