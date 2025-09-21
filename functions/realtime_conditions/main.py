# In get_realtime_conditions/main.py...

import functions_framework
import requests
import os
import json

@functions_framework.http
def get_realtime_conditions(request):
    """
    HTTP Cloud Function that fetches real-time weather data from the Tomorrow.io API.
    It expects a 'location' in the JSON payload.
    """
    API_KEY = os.environ.get("WEATHER_API_KEY")
    if not API_KEY:
        error_message = {"error": "API key is not configured."}
        return (json.dumps(error_message), 500, {'Content-Type': 'application/json'})

    request_json = request.get_json(silent=True)
    if not request_json or 'location' not in request_json:
        error_message = {"error": "Bad Request: JSON body with 'location' key is required."}
        return (json.dumps(error_message), 400, {'Content-Type': 'application/json'})
    
    location = request_json['location']
    
    API_URL = "https://api.tomorrow.io/v4/weather/realtime"
    
    # **FIX**: Separated params and headers. The API key now goes in the headers.
    params = {
        "location": location,
        "units": "metric"
    }
    headers = {
        "accept": "application/json",
        "apikey": API_KEY
    }
    
    try:
        # **FIX**: The requests.get call now correctly includes the headers.
        response = requests.get(API_URL, params=params, headers=headers)
        response.raise_for_status()
        
        weather_data = response.json()

        weather_codes = {
            1000: "Clear", 1100: "Mostly Clear", 1101: "Partly Cloudy",
            1102: "Mostly Cloudy", 1001: "Cloudy", 2000: "Fog",
            2100: "Light Fog", 4000: "Drizzle", 4001: "Rain",
            4200: "Light Rain", 4201: "Heavy Rain", 5000: "Snow",
            5001: "Flurries", 5100: "Light Snow", 5101: "Heavy Snow",
            8000: "Thunderstorm"
        }

        values = weather_data.get("data", {}).get("values", {})
        current_code = values.get("weatherCode")
        
        formatted_response = {
            "location": weather_data.get("location", {}).get("name"),
            "temperature_celsius": values.get("temperature"),
            "condition": weather_codes.get(current_code, "Unknown Conditions"),
            "humidity_percent": values.get("humidity"),
            "wind_speed_kph": values.get("windSpeed")
        }
        
        return (json.dumps(formatted_response), 200, {'Content-Type': 'application/json'})

    except requests.exceptions.HTTPError as err:
        error_message = {"error": f"API request failed for '{location}'. Please check the city name. (Status: {err.response.status_code})"}
        return (json.dumps(error_message), err.response.status_code, {'Content-Type': 'application/json'})
    
    except Exception as e:
        error_message = {"error": f"An unexpected error occurred: {str(e)}"}
        return (json.dumps(error_message), 500, {'Content-Type': 'application/json'})