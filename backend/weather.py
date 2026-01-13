# import requests

# API_KEY = "5311670d36f71189e7812c543276f3d1"
# BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


# def get_weather(city):
#     """
#     Fetch current weather data for a city
#     Returns temperature (C), humidity (%), rainfall (mm)
#     """

#     params = {
#         "q": city,
#         "appid": API_KEY,
#         "units": "metric"
#     }

#     response = requests.get(BASE_URL, params=params)

#     if response.status_code != 200:
#         raise Exception("City not found or API error")

#     data = response.json()

#     temperature = data["main"]["temp"]
#     humidity = data["main"]["humidity"]

#     # Rainfall may not always be present
#     rainfall = 0
#     if "rain" in data:
#         rainfall = data["rain"].get("1h", 0)

#     return temperature, humidity, rainfall


# if __name__ == "__main__":
#     temp, hum, rain = get_weather("Mumbai")
#     print("Temperature:", temp)
#     print("Humidity:", hum)
#     print("Rainfall:", rain)
import requests

# Replace this with your real API key from OpenWeatherMap
API_KEY = "5311670d36f71189e7812c543276f3d1"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Default weather values if API fails (for testing/demo)
DEFAULT_TEMP = 25.0     # Celsius
DEFAULT_HUMIDITY = 60   # %
DEFAULT_RAINFALL = 0    # mm

def get_weather(city):
    """
    Fetch current weather data for a city.
    Returns temperature (C), humidity (%), rainfall (mm)
    If API fails, returns default values.
    """
    try:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(BASE_URL, params=params)

        # Debug prints (optional)
        # print("Status Code:", response.status_code)
        # print("Response Text:", response.text[:200])

        # If API fails, use default
        if response.status_code != 200:
            print(f"⚠️ API Error ({response.status_code}). Using default weather values.")
            return DEFAULT_TEMP, DEFAULT_HUMIDITY, DEFAULT_RAINFALL

        data = response.json()

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]

        rainfall = 0
        if "rain" in data:
            rainfall = data["rain"].get("1h", 0)

        return temperature, humidity, rainfall

    except Exception as e:
        print("⚠️ Exception occurred:", e)
        print("Using default weather values.")
        return DEFAULT_TEMP, DEFAULT_HUMIDITY, DEFAULT_RAINFALL

# Test block
if __name__ == "__main__":
    city = "Mumbai"
    temp, hum, rain = get_weather(city)
    print(f"City: {city}")
    print(f"Temperature: {temp} °C")
    print(f"Humidity: {hum} %")
    print(f"Rainfall: {rain} mm")
