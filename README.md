# Multi-API Automation Suite

A collection of Python automation projects demonstrating API integration, data extraction, and real-time notification systems.

## Projects Overview

This repository contains three distinct automation projects that showcase various API integration techniques and real-world applications:

1. **Weather Alert System** - Automated weather monitoring with SMS notifications
2. **Billboard to Spotify Playlist Creator** - Historical music chart to playlist automation
3. **ISS Location Tracker** - Space station tracking with email notifications

## Technologies Used

- **Python 3.8+**
- **APIs**: OpenWeatherMap, Twilio, Spotify Web API, ISS Location API, Sunrise-Sunset API
- **Libraries**: requests, beautifulsoup4, spotipy, twilio, smtplib, python-dotenv
- **Authentication**: OAuth 2.0, API Keys, SMTP

## Project Details

### 1. Weather Alert System (`weather_alerts/`)

Monitors weather conditions and sends SMS notifications when specific conditions are met.

**Features:**
- Real-time weather data fetching using OpenWeatherMap API
- Location-based monitoring with latitude/longitude coordinates
- Automated SMS alerts via Twilio API
- Configurable weather condition thresholds

**Setup:**
1. Get API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Create [Twilio](https://www.twilio.com/) account and get credentials
3. Set environment variables for API keys
4. Configure your coordinates in the `.env` file

### 2. Billboard to Spotify Playlist Creator (`spotify_playlist/`)

Creates Spotify playlists based on historical Billboard Hot 100 charts.

**Features:**
- Web scraping of Billboard Hot 100 charts for any date
- Automatic Spotify playlist creation
- Song matching with year-based search optimization
- OAuth authentication flow with Spotify
- Error handling for songs not available on Spotify

**Setup:**
1. Create [Spotify Developer](https://developer.spotify.com/) application
2. Configure OAuth redirect URI
3. Install required dependencies
4. Run script and authenticate with Spotify

### 3. ISS Location Tracker (`iss_tracker/`)

Tracks the International Space Station and sends email notifications when it's visible.

**Features:**
- Real-time ISS position tracking
- Sunrise/sunset API integration for optimal viewing conditions
- Automated email notifications when ISS is overhead during dark hours
- Continuous monitoring with configurable intervals
- Location-based visibility calculations

**Setup:**
1. Configure your email credentials (use app passwords for Gmail)
2. Set your geographical coordinates
3. Run the script for continuous monitoring

## Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/multi-api-automation-suite.git
cd multi-api-automation-suite
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the root directory with your API credentials:

```bash
# Weather API
OWN_API_KEY=your_openweathermap_api_key

# Twilio
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE=+1234567890
YOUR_PHONE=+1234567890

# Spotify
SPOTIFY_CLIENT_ID=your_spotify_client_id
SPOTIFY_CLIENT_SECRET=your_spotify_client_secret
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback/
SPOTIFY_USERNAME=your_spotify_username

# Email
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password

# Location
MY_LAT=43.707743118532804
MY_LONG=-79.34123541620994
```

## Usage

### Weather Alerts
```bash
python weather_alerts/weather_monitor.py
```

### Spotify Playlist Creator
```bash
python spotify_playlist/playlist_creator.py
```

### ISS Tracker
```bash
python iss_tracker/iss_monitor.py
```

## File Structure

```
multi-api-automation-suite/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── weather_alerts/
│   ├── __init__.py
│   └── weather_monitor.py
├── spotify_playlist/
│   ├── __init__.py
│   └── playlist_creator.py
└── iss_tracker/
    ├── __init__.py
    └── iss_monitor.py
```

## API Documentation

### Weather Alerts
- **[OpenWeatherMap API](https://openweathermap.org/api)**: Weather data and forecasts
- **[Twilio API](https://www.twilio.com/docs/sms)**: SMS messaging service

### Spotify Playlist Creator
- **[Billboard.com](https://www.billboard.com/charts/hot-100)**: Web scraping for chart data
- **[Spotify Web API](https://developer.spotify.com/documentation/web-api/)**: Playlist creation and track search

### ISS Tracker
- **[ISS Location API](http://open-notify.org/Open-Notify-API/ISS-Location-Now/)**: Real-time space station coordinates
- **[Sunrise-Sunset API](https://sunrise-sunset.org/api)**: Day/night calculations
- **SMTP**: Email notifications via Gmail

## Features Demonstrated

- **API Integration**: Multiple REST API implementations
- **Authentication**: OAuth 2.0, API keys, and SMTP authentication
- **Data Processing**: JSON parsing and data transformation
- **Web Scraping**: HTML parsing with BeautifulSoup
- **Error Handling**: Robust error management and logging
- **Automation**: Scheduled tasks and continuous monitoring
- **Notifications**: Multi-channel alert systems (SMS, Email)

## Security Considerations

- All sensitive credentials are stored in environment variables
- API keys are never hardcoded in source files
- OAuth tokens are securely managed
- Email passwords use app-specific passwords

## Getting API Keys

### OpenWeatherMap
1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for free account
3. Get your API key from dashboard

### Twilio
1. Sign up at [Twilio](https://www.twilio.com/)
2. Get Account SID and Auth Token from console
3. Purchase a phone number for SMS

### Spotify
1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/)
2. Create new app
3. Get Client ID and Client Secret
4. Set redirect URI to `http://127.0.0.1:8888/callback/`

### Gmail (for ISS tracker)
1. Enable 2-factor authentication
2. Generate App Password in Google Account settings
3. Use app password instead of regular password

## Troubleshooting

### Common Issues:
- **API Rate Limits**: Some APIs have rate limits - add delays between requests
- **Authentication Errors**: Check that all API keys are correctly set in `.env`
- **Email Issues**: Use app-specific passwords for Gmail
- **Spotify OAuth**: Make sure redirect URI matches exactly

### Error Messages:
- `Missing required environment variables`: Check your `.env` file
- `Authentication failed`: Verify API keys are correct
- `Connection timeout`: Check internet connection

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Make your changes
4. Add tests if applicable
5. Commit changes (`git commit -m 'Add new feature'`)
6. Push to branch (`git push origin feature/new-feature`)
7. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

- Ensure compliance with all API terms of service
- Use appropriate rate limiting for API calls
- Keep your API credentials secure and never commit them to version control
- The ISS tracker runs continuously - monitor resource usage
- Test with small data sets first

## Author

**Sharique Anjum**
- Email: sharique.anj@gmail.com

---

*This project demonstrates practical API integration skills for data analysis and automation use cases commonly found in business environments.*
