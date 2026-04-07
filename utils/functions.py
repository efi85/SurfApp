import requests
import streamlit as st
import pandas as pd
from datetime import datetime, timezone, timedelta
import pytz
from config import (
    OPENWEATHER_API_KEY,
    OPENWEATHER_BASE_URL,
    NOAA_BASE_URL,
    NOAA_TIDES_BASE_URL,
    STORMGLASS_API_KEY,
    STORMGLASS_BASE_URL,
)

# Predefined descriptions for elements in OpenWeather response
KEY_DESCRIPTIONS = {
    "coord.lat": "Latitude of the location.",
    "coord.lon": "Longitude of the location.",
    "weather": "Array of weather conditions.",
    "weather.main": "Short description of the weather condition.",
    "weather.description": "Detailed description of the weather condition.",
    "main.temp": "Current temperature in Celsius.",
    "main.feels_like": "Perceived temperature in Celsius.",
    "main.temp_min": "Minimum temperature in Celsius.",
    "main.temp_max": "Maximum temperature in Celsius.",
    "main.pressure": "Atmospheric pressure in hPa.",
    "main.humidity": "Humidity percentage.",
    "wind.speed": "Wind speed in m/s.",
    "wind.deg": "Wind direction in degrees.",
    "wind.gust": "Wind gust speed in m/s.",
    "clouds.all": "Cloud coverage in percentage.",
    "dt": "Unix timestamp of weather data.",
    "sys.country": "Country code.",
    "sys.sunrise": "Sunrise time (Unix timestamp).",
    "sys.sunset": "Sunset time (Unix timestamp).",
    "timezone": "Timezone offset in seconds from UTC.",
    "name": "Location name.",
}

# ------------------ API Calls ------------------

def get_weather(lat, lon):
    url = f"{OPENWEATHER_BASE_URL}/weather?lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if "main" in data:
            return data
        else:
            return {"error": data.get("message", "Unexpected response")}
    except requests.RequestException as e:
        return {"error": str(e)}

def get_noaa_marine_forecast(lat, lon):
    """Fetch NOAA marine forecast for given coordinates."""
    url = f"{NOAA_BASE_URL}/points/{lat},{lon}"
    response = requests.get(url)
    if response.status_code != 200:
        return f"Error: {response.status_code} - {response.text}", None
    data = response.json()
    forecast_url = data["properties"]["forecast"]
    forecast_response = requests.get(forecast_url)
    forecast_data = forecast_response.json()
    if "properties" in forecast_data and "periods" in forecast_data["properties"]:
        period = forecast_data["properties"]["periods"][0]
        return f"{period['name']}: {period['detailedForecast']}", period["temperature"]
    return "No forecast available", None

def get_noaa_tides(station_id):
    """Fetch NOAA tide predictions for a station."""
    today = datetime.utcnow().strftime("%Y%m%d")
    tomorrow = (datetime.utcnow() + timedelta(days=1)).strftime("%Y%m%d")
    url = f"{NOAA_TIDES_BASE_URL}?product=predictions&datum=MLLW&station={station_id}&time_zone=lst_ldt&units=metric&interval=hilo&begin_date={today}&end_date={tomorrow}&format=json"
    response = requests.get(url)
    if response.status_code != 200:
        return f"Error: {response.status_code} - {response.text}"
    try:
        data = response.json()
    except Exception as e:
        return f"Error parsing JSON: {e}"
    return data.get("predictions", f"Unexpected API response: {data}")

def get_stormglass(lat, lon):
    from config import STORMGLASS_API_KEY, STORMGLASS_BASE_URL
    headers = {"Authorization": STORMGLASS_API_KEY}
    params = (
        "airTemperature,pressure,cloudCover,currentDirection,currentSpeed,"
        "dewPointTemperature,humidity,precipitation,rain,snow,swellDirection,"
        "swellHeight,swellPeriod,visibility,waterTemperature,waveDirection,"
        "waveHeight,wavePeriod,windDirection,windSpeed"
    )
    url = f"{STORMGLASS_BASE_URL}?lat={lat}&lng={lon}&params={params}"
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    return {"error": f"{response.status_code} - {response.text}"}

# ------------------ Helpers ------------------

def extract_data(data):
    """Flatten nested weather JSON into rows."""
    rows = []
    def recursive_extract(d, parent_key=""):
        if isinstance(d, dict):
            for key, value in d.items():
                new_key = f"{parent_key}.{key}" if parent_key else key
                description = KEY_DESCRIPTIONS.get(new_key, "No description available")
                if isinstance(value, (dict, list)):
                    recursive_extract(value, new_key)
                else:
                    rows.append([new_key, value, description])
        elif isinstance(d, list):
            for idx, item in enumerate(d):
                recursive_extract(item, f"{parent_key}[{idx}]")
    recursive_extract(data)
    return rows

def display_data_table(data):
    """Display weather data in a table."""
    rows = extract_data(data)
    df = pd.DataFrame(rows, columns=["Element", "Value", "Description"])
    st.write(df)

def get_progress_value(temp): return min(1, max(0, (temp - 20) / 50))
def get_humidity_progress(h): return min(1, max(0, h / 100))
def get_pressure_progress(p): return min(1, max(0, (p - 1000) / 200))
def get_wind_progress(ws): return min(1, max(0, ws / 20))
def convert_to_kmh(speed_mps): return speed_mps * 3.6
def format_time(timestamp, tz_offset): return (datetime.utcfromtimestamp(timestamp) + timedelta(seconds=tz_offset)).strftime("%H:%M:%S")

def get_wind_direction_arrow(deg):
    arrows = {'North':'↑','Northeast':'↗','East':'→','Southeast':'↘','South':'↓','Southwest':'↙','West':'←','Northwest':'↖'}
    if deg >= 337.5 or deg < 22.5: return f"{arrows['North']} North"
    elif 22.5 <= deg < 67.5: return f"{arrows['Northeast']} Northeast"
    elif 67.5 <= deg < 112.5: return f"{arrows['East']} East"
    elif 112.5 <= deg < 157.5: return f"{arrows['Southeast']} Southeast"
    elif 157.5 <= deg < 202.5: return f"{arrows['South']} South"
    elif 202.5 <= deg < 247.5: return f"{arrows['Southwest']} Southwest"
    elif 247.5 <= deg < 292.5: return f"{arrows['West']} West"
    elif 292.5 <= deg < 337.5: return f"{arrows['Northwest']} Northwest"