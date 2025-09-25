"""
Weather Alert System
Monitors weather conditions and sends SMS notifications via Twilio when specific conditions are met.
"""

import requests
from twilio.rest import Client
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
API_KEY = os.getenv("OWN_API_KEY")
MY_LAT = float(os.getenv("MY_LAT", "43.707743118532804"))
MY_LONG = float(os.getenv("MY_LONG", "-79.34123541620994"))
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE = os.getenv("TWILIO_PHONE")
YOUR_PHONE = os.getenv("YOUR_PHONE")

# OpenWeatherMap API endpoint
OWN_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"

def get_weather_data():
    """Fetch weather data from OpenWeatherMap API"""
    weather_params = {
        "lat": MY_LAT,
        "lon": MY_LONG,
        "appid": API_KEY,
        "cnt": 4,  # Get next 4 forecasts (12 hours)
    }
    
    try:
        response = requests.get(OWN_ENDPOINT, params=weather_params)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None

def check_rain_conditions(weather_data):
    """Check if rain is expected in the forecast"""
    will_rain = False
    
    for hour_data in weather_data["list"]:
        condition_code = hour_data["weather"][0]["id"]
        # Weather codes below 700 typically indicate rain/precipitation
        if int(condition_code) < 700:
            will_rain = True
            break
    
    return will_rain

def send_sms_notification(message):
    """Send SMS notification via Twilio"""
    try:
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            body=message,
            from_=TWILIO_PHONE,
            to=YOUR_PHONE,
        )
        print(f"SMS sent successfully. Status: {message.status}")
        return True
    except Exception as e:
        print(f"Error sending SMS: {e}")
        return False

def main():
    """Main function to check weather and send alerts"""
    print("Weather Alert System Starting...")
    
    # Validate required environment variables
    required_vars = [API_KEY, TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE, YOUR_PHONE]
    if not all(required_vars):
        print("Error: Missing required environment variables. Please check your .env file.")
        return
    
    # Get weather data
    weather_data = get_weather_data()
    if not weather_data:
        return
    
    print(f"Weather data retrieved for coordinates: {MY_LAT}, {MY_LONG}")
    
    # Check rain conditions
    will_rain = check_rain_conditions(weather_data)
    
    if will_rain:
        message = "Rain is expected in your area today. Don't forget your umbrella!"
        print("Rain detected in forecast. Sending alert...")
    else:
        message = "It's not going to rain today. Enjoy the weather!"
        print("No rain expected. Sending clear weather notification...")
    
    # Send SMS notification
    send_sms_notification(message)

if __name__ == "__main__":
    main()
