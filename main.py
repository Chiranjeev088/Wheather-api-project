import requests
import os
import json
from dotenv import load_dotenv,find_dotenv

load_dotenv(find_dotenv())
API_KEY = os.getenv("API_KEY")


def geoinfo(city):
    url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"
    response = requests.get(url)
    if response.status_code != 200:
        print("Error fetching geographical data.")
        return None
    data = response.json()
    return data

def get_weather_data( geo_data):
    if geo_data is None:
        print("Error fetching geographical data.")
        return None
    lat = geo_data[0]['lat']
    lon = geo_data[0]['lon']
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code != 200:
        print("Error fetching weather data.")
        return None
    data = response.json()
    return data


print("Welcome to the Weather App!")

city = input("Enter the city name: ")
print("Fetching weather data...")

geo_data = geoinfo(city)

if not geo_data:
    print("City not found or geographical request failed.")
    exit()

print("\nGeographical data fetched successfully!")
print(f"Latitude of {city}:{geo_data[0]['lat']} ")
print(f"Longitude of {city}:{geo_data[0]['lon']} ")

weather_data = get_weather_data(geo_data)

if weather_data is None:
        print("Error fetching weather data.")
        exit()
print("\nWeather data fetched successfully!")
print(f"Temperature of min {city}:{weather_data['main']['temp_min']} ")
print(f"Temperature of max {city}:{weather_data['main']['temp_max']} ")
print(f"Temperature of {city}:{weather_data['main']['temp']} ")
print(f"Humidity of {city}:{weather_data['main']['humidity']} ")


