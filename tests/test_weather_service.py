import pytest
from unittest.mock import patch, Mock
from weather_service import get_weather


class TestGetWeather:
    @patch("weather_service.requests.get")
    def test_get_weather_valid_location(self, mock_get):
        """Test get_weather with a valid location."""
        # Arrange
        mock_response = Mock()
        mock_response.json.return_value = {
            "location": "New York",
            "temperature": 72,
            "condition": "Sunny"
        }
        mock_get.return_value = mock_response

        # Act
        result = get_weather("New York")

        # Assert
        assert result["location"] == "New York"
        assert result["temperature"] == 72
        assert result["condition"] == "Sunny"

    @patch("weather_service.requests.get")
    def test_get_weather_correct_url_called(self, mock_get):
        """Test that the correct URL is called for a given location."""
        # Arrange
        mock_response = Mock()
        mock_response.json.return_value = {}
        mock_get.return_value = mock_response

        # Act
        get_weather("London")

        # Assert
        mock_get.assert_called_once_with("https://api.weather.com/v3/weather/London")

    @patch("weather_service.requests.get")
    def test_get_weather_url_with_special_characters(self, mock_get):
        """Test that special characters in location are handled correctly in URL."""
        # Arrange
        mock_response = Mock()
        mock_response.json.return_value = {}
        mock_get.return_value = mock_response

        # Act
        get_weather("Los Angeles")

        # Assert
        mock_get.assert_called_once_with("https://api.weather.com/v3/weather/Los Angeles")

    @patch("weather_service.requests.get")
    def test_get_weather_different_locations(self, mock_get):
        """Test get_weather with multiple different locations."""
        # Arrange
        mock_response = Mock()
        mock_response.json.return_value = {"temperature": 50}
        mock_get.return_value = mock_response

        locations = ["Paris", "Tokyo", "Sydney"]

        # Act & Assert
        for location in locations:
            get_weather(location)
            expected_url = f"https://api.weather.com/v3/weather/{location}"
            assert any(call[0][0] == expected_url for call in mock_get.call_args_list)

    @patch("weather_service.requests.get")
    def test_get_weather_returns_json_data(self, mock_get):
        """Test that get_weather returns parsed JSON data."""
        # Arrange
        weather_data = {
            "location": "Berlin",
            "temperature": 65,
            "condition": "Cloudy",
            "humidity": 75,
            "wind_speed": 12
        }
        mock_response = Mock()
        mock_response.json.return_value = weather_data
        mock_get.return_value = mock_response

        # Act
        result = get_weather("Berlin")

        # Assert
        assert result == weather_data
        mock_response.json.assert_called_once()

    @patch("weather_service.requests.get")
    def test_get_weather_with_empty_response(self, mock_get):
        """Test get_weather with empty JSON response."""
        # Arrange
        mock_response = Mock()
        mock_response.json.return_value = {}
        mock_get.return_value = mock_response

        # Act
        result = get_weather("Unknown")

        # Assert
        assert result == {}

    @patch("weather_service.requests.get")
    def test_get_weather_with_complex_data_structure(self, mock_get):
        """Test get_weather with complex nested JSON data."""
        # Arrange
        weather_data = {
            "location": "Tokyo",
            "current": {
                "temperature": 68,
                "condition": "Rainy"
            },
            "forecast": [
                {"day": "Monday", "high": 70, "low": 60},
                {"day": "Tuesday", "high": 72, "low": 62}
            ]
        }
        mock_response = Mock()
        mock_response.json.return_value = weather_data
        mock_get.return_value = mock_response

        # Act
        result = get_weather("Tokyo")

        # Assert
        assert result["location"] == "Tokyo"
        assert result["current"]["temperature"] == 68
        assert len(result["forecast"]) == 2

    @patch("weather_service.requests.get")
    def test_get_weather_request_is_called_once(self, mock_get):
        """Test that requests.get is called exactly once per get_weather call."""
        # Arrange
        mock_response = Mock()
        mock_response.json.return_value = {"temp": 25}
        mock_get.return_value = mock_response

        # Act
        get_weather("Madrid")

        # Assert
        assert mock_get.call_count == 1

    @patch("weather_service.requests.get")
    def test_get_weather_multiple_calls_track_all(self, mock_get):
        """Test that multiple calls to get_weather are all tracked."""
        # Arrange
        mock_response = Mock()
        mock_response.json.return_value = {"temperature": 25}
        mock_get.return_value = mock_response

        # Act
        get_weather("Rome")
        get_weather("Venice")
        get_weather("Milan")

        # Assert
        assert mock_get.call_count == 3
        assert mock_get.call_args_list[0][0][0] == "https://api.weather.com/v3/weather/Rome"
        assert mock_get.call_args_list[1][0][0] == "https://api.weather.com/v3/weather/Venice"
        assert mock_get.call_args_list[2][0][0] == "https://api.weather.com/v3/weather/Milan"
