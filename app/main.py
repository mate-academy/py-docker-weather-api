import os
import requests


def get_weather() -> None:

    api_key = os.environ["API_KEY"]

    res = requests.get(
        f"https://api.weatherapi.com/v1/current.json?key={api_key}&q=Paris"
    )

    location = res.json().get("location")
    current = res.json().get("current")

    city = f"{location.get('name')}/{location.get('country')}"
    time = location.get("localtime")
    temperature = current.get("temp_c")
    condition = current.get("condition").get("text")

    print("Performing request to Weather API for city Paris...")
    print(f"{city} {time} Weather: {temperature} Celsius, {condition}")


if __name__ == "__main__":
    get_weather()
