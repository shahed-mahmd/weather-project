def get_today_details(data):
    """
    Extracts today's details from the weather data.
    """
    temp_today = data["current"]["temperature_2m"]
    rain_amount = data["daily"]["precipitation_sum"][0]
    rain_today = "Yes" if rain_amount > 0 else "NO"
    sunrise_today = data["daily"]["sunrise"][0]
    sunset_today = data["daily"]["sunset"][0]
    return temp_today, rain_today, sunrise_today, sunset_today


def get_tomorrow_details(data):
    """
    Extracts tomorrow's details from the weather data.
    """
    temp_tomorrow = data["daily"]["temperature_2m_max"][1]
    rain_amount = data["daily"]["precipitation_sum"][1]
    rain_tomorrow = "Yes" if rain_amount > 0 else "NO"
    sunrise_tomorrow = data["daily"]["sunrise"][1]
    sunset_tomorrow = data["daily"]["sunset"][1]
    return temp_tomorrow, rain_tomorrow, sunrise_tomorrow, sunset_tomorrow


