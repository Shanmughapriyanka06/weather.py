import unittest
from unittest.mock import patch, MagicMock
from weather import get_coordinates, get_weather, print_report

class TestWeather(unittest.TestCase):
    @patch("weather.requests.get")
    def test_get_coordinates_success(self, mock_get):
        mock_get.return_value.json.return_value = {
            "results": [{"latitude": 13.08, "longitude": 80.27, "name": "Chennai", "country": "India"}]
        }
        mock_get.return_value.raise_for_status.return_value = None
        result = get_coordinates("Chennai")
        self.assertEqual(result[2], "Chennai")

    @patch("weather.requests.get")
    def test_get_coordinates_not_found(self, mock_get):
        mock_get.return_value.json.return_value = {"results": []}
        mock_get.return_value.raise_for_status.return_value = None
        self.assertIsNone(get_coordinates("UnknownCity123"))

    @patch("weather.requests.get")
    def test_get_weather_no_internet(self, mock_get):
        import requests
        mock_get.side_effect = requests.exceptions.ConnectionError()
        self.assertIsNone(get_weather(13.08, 80.27))

    def test_print_report(self):
        data = {
            "current": {"temperature_2m": 30, "precipitation": 0, "wind_speed_10m": 12},
            "daily": {"precipitation_probability_max": [20]}
        }
        print_report("Chennai", "India", data)

if __name__ == "__main__":
    unittest.main()
