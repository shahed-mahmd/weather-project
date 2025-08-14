import requests

def get_Weather_data(lat,lon):
    api_key = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=sunrise,sunset,temperature_2m_max,precipitation_sum&current=temperature_2m,precipitation&timezone=auto"
    try:
        response = requests.get(api_key)    
        response.raise_for_status()
        weather_data = response.json()
        return weather_data
    except requests.exceptions.RequestException as e:
        print(f"Error could not connect the the Api. {e}")
        return None


