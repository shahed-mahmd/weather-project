from complexweather import (
    get_Weather_data,
    get_today_details,
    get_tomorrow_details,
)


def main():
    input_lat = input("Enter the latitude: ")
    input_lon = input("Enter the longitude: ")
    print("Fetching weather forecast....")
    weather_data = get_Weather_data(input_lat,input_lon)

    if weather_data:
        temp_unit = weather_data["current_units"]["temperature_2m"]

        temp_today, rain_today, sunrise_today, sunset_today = get_today_details(weather_data)
        temp_tomorrow, rain_tomorrow, sunrise_tomorrow, sunset_tomorrow = get_tomorrow_details(weather_data)

        print("\n--- Weather for Today ---")
        print(f"Temperature Now: {temp_today}{temp_unit}")
        print(f"Will it rain? {rain_today}")
        print(f"Sunrise: {sunrise_today}")
        print(f"Sunset:  {sunset_today}")

        print("\n--- Forecast for Tomorrow ---")
        print(f"Maximum Temperature: {temp_tomorrow}{temp_unit}")
        print(f"Will it rain? {rain_tomorrow}")
        print(f"Sunrise: {sunrise_tomorrow}")
        print(f"Sunset:  {sunset_tomorrow}")
    else:
        print("Program failed to get weather data. Please check your connection.")


if __name__ == "__main__":
    main()


