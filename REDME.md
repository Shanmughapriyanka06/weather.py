# Weather Report from a Public API

Fetch weather for any city using Open-Meteo API. No API key needed.

## How to Run
pip install requests
python weather.py

## How to Run Tests
python -m unittest test_weather.py -v

## Sample Output
Enter city name: Chennai
Weather Report for Chennai, India
Temperature: 30 C
Chance of Rain: 20%
Wind Speed: 12 km/h
Precipitation: 0 mm

## Features
- Geocoding to get coordinates
- Current temperature, rain chance, wind speed
- Handles unknown city, no internet, timeout
