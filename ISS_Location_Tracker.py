"""
ISS Location Tracker with Email Notifications
Tracks the International Space Station and sends email notifications when it's visible overhead.
"""

import requests
from datetime import datetime
import smtplib
import time
import os
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Load environment variables
load_dotenv()

# Configuration
MY_LAT = float(os.getenv("MY_LAT", "51.507351"))
MY_LONG = float(os.getenv("MY_LONG", "-0.127758"))
MY_EMAIL = os.getenv("EMAIL_ADDRESS")
MY_PASSWORD = os.getenv("EMAIL_PASSWORD")

# API Endpoints
ISS_API_URL = "http://api.open-notify.org/iss-now.json"
SUNRISE_API_URL = "https://api.sunrise-sunset.org/json"

def get_iss_position():
    """Get current ISS position from API"""
    try:
        response = requests.get(ISS_API_URL)
        response.raise_for_status()
        data = response.json()
        
        iss_latitude = float(data["iss_position"]["latitude"])
        iss_longitude = float(data["iss_position"]["longitude"])
        
        return iss_latitude, iss_longitude
    
    except requests.RequestException as e:
        print(f"Error fetching ISS position: {e}")
        return None, None

def is_iss_overhead():
    """Check if ISS is within +5 or -5 degrees of user's position"""
    iss_lat, iss_long = get_iss_position()
    
    if iss_lat is None or iss_long is None:
        return False
    
    print(f"ISS Position: {iss_lat:.2f}, {iss_long:.2f}")
    print(f"My Position: {MY_LAT:.2f}, {MY_LONG:.2f}")
    
    # Check if ISS is within viewing range (±5 degrees)
    lat_in_range = MY_LAT - 5 <= iss_lat <= MY_LAT + 5
    long_in_range = MY_LONG - 5 <= iss_long <= MY_LONG + 5
    
    overhead = lat_in_range and long_in_range
    
    if overhead:
        print("ISS is overhead!")
    else:
        print("ISS is not currently overhead.")
    
    return overhead

def get_sunrise_sunset_times():
    """Get sunrise and sunset times for user's location"""
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }
    
    try:
        response = requests.get(SUNRISE_API_URL, params=parameters)
        response.raise_for_status()
        data = response.json()
        
        sunrise_utc = data["results"]["sunrise"]
        sunset_utc = data["results"]["sunset"]
        
        # Extract hour from UTC time
        sunrise_hour = int(sunrise_utc.split("T")[1].split(":")[0])
        sunset_hour = int(sunset_utc.split("T")[1].split(":")[0])
        
        return sunrise_hour, sunset_hour
    
    except requests.RequestException as e:
        print(f"Error fetching sunrise/sunset times: {e}")
        return None, None

def is_dark():
    """Check if it's currently dark (between sunset and sunrise)"""
    sunrise_hour, sunset_hour = get_sunrise_sunset_times()
    
    if sunrise_hour is None or sunset_hour is None:
        return False
    
    current_hour = datetime.utcnow().hour
    
    print(f"Current UTC hour: {current_hour}")
    print(f"Sunset UTC hour: {sunset_hour}, Sunrise UTC hour: {sunrise_hour}")
    
    # Check if current time is between sunset and sunrise
    if sunset_hour < sunrise_hour:  # Sunset is before midnight
        is_dark_time = current_hour >= sunset_hour or current_hour <= sunrise_hour
    else:  # Sunset is after midnight (edge case)
        is_dark_time = sunset_hour <= current_hour <= sunrise_hour
    
    print(f"Is it dark? {is_dark_time}")
    return is_dark_time

def send_email_notification():
    """Send email notification about ISS visibility"""
    if not MY_EMAIL or not MY_PASSWORD:
        print("Email credentials not configured. Skipping email notification.")
        return False
    
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = MY_EMAIL
        msg['To'] = MY_EMAIL
        msg['Subject'] = "ISS Alert: Look Up!"
        
        body = f"""
        The International Space Station is currently passing overhead!
        
        Go outside and look up at the sky - you might be able to see it as a bright moving point of light.
        
        ISS tracking details:
        - Time: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        - Location: {MY_LAT:.2f}°, {MY_LONG:.2f}°
        
        This is an automated message from your ISS tracker.
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Send email
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(MY_EMAIL, MY_PASSWORD)
            server.send_message(msg)
        
        print("Email notification sent successfully!")
        return True
    
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def main():
    """Main monitoring loop"""
    print("ISS Location Tracker Starting...")
    print(f"Monitoring location: {MY_LAT:.2f}, {MY_LONG:.2f}")
    print("Press Ctrl+C to stop monitoring")
    print("-" * 50)
    
    # Validate email configuration
    if not MY_EMAIL or not MY_PASSWORD:
        print("Warning: Email credentials not configured. Email notifications will be disabled.")
        print("Please set EMAIL_ADDRESS and EMAIL_PASSWORD in your .env file.")
    
    try:
        while True:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"\n[{current_time}] Checking ISS position...")
            
            # Check conditions
            iss_overhead = is_iss_overhead()
            dark_outside = is_dark()
            
            if iss_overhead and dark_outside:
                print("ISS is visible! Sending notification...")
                email_sent = send_email_notification()
                
                if email_sent:
                    print("Notification sent successfully!")
                else:
                    print("Failed to send notification")
                
                # Wait longer after sending notification to avoid spam
                print("Waiting 10 minutes before next check...")
                time.sleep(600)  # 10 minutes
            
            elif iss_overhead and not dark_outside:
                print("ISS is overhead but it's daytime - not visible")
                time.sleep(60)  # Check again in 1 minute
            
            elif not iss_overhead and dark_outside:
                print("It's dark but ISS is not overhead")
                time.sleep(60)  # Check again in 1 minute
            
            else:
                print("Conditions not met for ISS visibility")
                time.sleep(60)  # Check again in 1 minute
    
    except KeyboardInterrupt:
        print("\nISS tracking stopped by user.")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
