import requests

API_KEY =  "b852e4468a32741b9f506a3200546d02"

# Create a weather function
def get_weather(city):
    print("Weather function started")

    # Create API URL
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    # Try and Except
    try:
        response = requests.get(url)

        # Convert Response into Json
        data = response.json()

    except Exception as e:
        print("An error occurred")
        print(e)
        return

    # Check API Status
    if data["cod"] == 200:

        # Extract City and Country
        name = data["name"]
        country = data["sys"]["country"]

        # Extract Temperature
        temp = data["main"]["temp"]

        # Extract Humidity
        humidity = data["main"]["humidity"]

        # Extract Weather Condition
        weather = data["weather"][0]["description"]

        # Display Weather Information
        print("\n--- Weather Information---")
        print(f"city :{name},{country}")
        print(f"Temperature : {temp}")
        print(f"Humidity : {humidity}%")
        print(f"Condition : {weather.capitalize()}")

    # Else Condition
    else:
        print("city not found! please enter a valid city name.")

# Main Program

print("====Weather Information App====")

city = input("Enter city name:")

get_weather(city)
