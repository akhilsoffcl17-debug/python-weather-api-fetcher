import os
import requests

def fetch_weather(city_name, api_key):
    # Construct endpoint URL
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city_name,
        "appid": "YOUR_OPENWEATHERMAP_API_KEY",
        "units": "metric"
    }

    try:
        response = requests.get(base_url, params=params)
        
        # Check HTTP status code
        if response.status_code == 200:
            data = response.json()
            temp = data['main']['temp']
            humidity = data['main']['humidity']
            description = data['weather'][0]['description']
            
            print(f"--- Weather Report for {city_name} ---")
            print(f"Status Code: {response.status_code} OK")
            print(f"Temperature: {temp}°C")
            print(f"Humidity: {humidity}%")
            print(f"Condition: {description.title()}")
        elif response.status_code == 401:
            print("Error 401: Invalid or unactivated API Key.")
        elif response.status_code == 404:
            print(f"Error 404: City '{city_name}' not found.")
        else:
            print(f"Failed with Status Code: {response.status_code}")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Replace with your actual key to test locally
    API_KEY = "YOUR_OPENWEATHERMAP_API_KEY"
    TARGET_CITY = "Bengaluru"
    
    fetch_weather(TARGET_CITY, API_KEY)
