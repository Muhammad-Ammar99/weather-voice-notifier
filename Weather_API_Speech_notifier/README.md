# weather-notify 🌤️

A Python script that fetches real-time weather data for a specified city using [WeatherAPI](https://www.weatherapi.com/), announces it via text-to-speech (`espeak`), and sends a desktop notification with current conditions.

## Features
- 🌡️ Current temperature (°C and °F) with feels-like values
- 💧 Humidity percentage
- 🔊 Voice announcement via `espeak` (Linux)
- 🔔 Desktop notification via `pynotifier`

## Requirements

- Python 3.7+
- Linux (for `espeak` and desktop notifications)
- A free API key from [weatherapi.com](https://www.weatherapi.com/)

## Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/weather-notify.git
   cd weather-notify
   ```

2. **Install dependencies**
   ```bash
   pip install requests python-dotenv pynotifier
   ```

3. **Add your API key**
   ```bash
   cp .env.example .env
   ```
   Open `.env` and replace `your_api_key_here` with your actual key from [weatherapi.com](https://www.weatherapi.com/).

4. **Set your city** (optional)

   Open `weather_notify.py` and change:
   ```python
   CITY = "Karachi"  # Change to your city
   ```

5. **Run it**
   ```bash
   python weather_notify.py
   ```

## ⚠️ Important: Keep your API key private

- Your `.env` file is listed in `.gitignore` and will **not** be uploaded to GitHub.
- **Never** paste your key directly into the Python file.
- The `.env.example` file shows others the format without exposing your key.
