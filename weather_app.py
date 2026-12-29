import requests

# Unga OpenWeatherMap API key-a inga paste pannunga
API_KEY = "YOUR_API_KEY_HERE"
URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}

    try:
        response = requests.get(URL, params=params, timeout=10)
        data = response.json()
    except (requests.exceptions.RequestException, ValueError):
        print("Network error! Internet connection check pannunga.")
        return

    if response.status_code == 200:
        name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]

        print("\n--- Weather Information ---")
        print(f"City        : {name}, {country}")
        print(f"Temperature : {temp}°C")
        print(f"Humidity    : {humidity}%")
        print(f"Condition   : {weather.capitalize()}")
    elif response.status_code == 401:
        print("Invalid API key! Key-a check pannunga.")
    elif response.status_code == 404:
        print("City not found! Please enter a valid city name.")
    else:
        print("Error:", data.get("message", "Unknown error"))


# Main Program
print("==== Weather Information App ====")
city = input("Enter city name: ").strip()
get_weather(city)
