import os
import sys
from pynotifier import Notification
import requests
from dotenv import load_dotenv


load_dotenv()


def get_weather(city_name: str) -> dict:
    """Fetch current weather data for the given city from WeatherAPI."""
    api_key = os.environ.get("W_API_KEY")

    if not api_key:
        print("Error: W_API_KEY not found. Please set it in your .env file.")
        sys.exit(1)

    url = (
        "http://api.weatherapi.com/v1/current.json"
        f"?key={api_key}&q={city_name}"
    )

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect. Check your internet connection.")
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        error_msg = response.json().get("error", {}).get("message", str(e))
        print(f"API Error: {error_msg}")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        sys.exit(1)

    return response.json()


def parse_weather(data: dict) -> dict:
    """Extract relevant fields from the API response."""
    return {
        "location": data["location"]["name"],
        "time":     data["location"]["localtime"],
        "temp_c":   data["current"]["temp_c"],
        "temp_f":   data["current"]["temp_f"],
        "feels_like_c": data["current"]["feelslike_c"],
        "feels_like_f": data["current"]["feelslike_f"],
        "humidity":  data["current"]["humidity"],
        "condition": data["current"]["condition"]["text"],
    }


def display_weather(w: dict) -> None:
    """Print weather details to the console."""
    print(f"Location  : {w['location']}")
    print(f"Time      : {w['time']}")
    print(f"Temp      : {w['temp_c']} °C  /  {w['temp_f']} °F")
    print(f"Feels like: {w['feels_like_c']} °C  /  {w['feels_like_f']} °F")
    print(f"Humidity  : {w['humidity']}%")
    print(f"Condition : {w['condition']}")


def speak_weather(w: dict) -> None:
    """Announce weather details using espeak (Linux only)."""
    text = (
        f"Today is {w['time']}. "
        f"Weather in {w['location']} is {w['temp_c']} degrees Celsius "
        f"and feels like {w['feels_like_c']} degrees. "
        f"Humidity is {w['humidity']} percent. "
        f"Condition is {w['condition']}."
    )
    os.system(f'espeak -ven-us+f5 -s 130 "{text}"')


def send_notification(w: dict) -> None:
    """Send a desktop notification with the current weather."""
    description = (
        f"Location : {w['location']}\n"
        f"Temp     : {w['temp_c']} °C\n"
        f"Condition: {w['condition']}\n"
        f"Humidity : {w['humidity']}%"
    )
    Notification(
        title="Weather Update",
        description=description,
        duration=10,
        urgency="normal"
    ).send()


if __name__ == "__main__":
    CITY = "Karachi"  # Change this to your city

    weather_data = get_weather(CITY)
    weather = parse_weather(weather_data)

    display_weather(weather)
    speak_weather(weather)
    send_notification(weather)
