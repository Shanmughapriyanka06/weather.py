import requests

def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city, "count": 1}
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        if not data.get("results"):
            return None
        result = data["results"][0]
        return result["latitude"], result["longitude"], result["name"], result.get("country", "")
    except requests.exceptions.RequestException:
        return None

def get_weather(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,precipitation,wind_speed_10m",
        "daily": "precipitation_probability_max",
        "timezone": "auto"
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None

def print_report(city, country, data):
    current = data["current"]
    rain_chance = data["daily"]["precipitation_probability_max"][0]
    print(f"Weather Report for {city}, {country}")
    print(f"Temperature: {current['temperature_2m']} C")
    print(f"Chance of Rain: {rain_chance}%")
    print(f"Wind Speed: {current['wind_speed_10m']} km/h")
    print(f"Precipitation: {current['precipitation']} mm")

def main():
    city = input("Enter city name: ").strip()
    if not city:
        print("Please enter a city name.")
        return
    coords = get_coordinates(city)
    if coords is None:
        print("City not found or no internet. Please check city name and try again.")
        return
    lat, lon, name, country = coords
    data = get_weather(lat, lon)
    if data is None:
        print("Could not fetch weather. Check internet connection.")
        return
    print_report(name, country, data)

if __name__ == "__main__":
    main()
