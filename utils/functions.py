import requests
import pandas as pd
from datetime import datetime, timedelta
from database.models import *
from config import (
    OPENWEATHER_API_KEY,
    OPENWEATHER_BASE_URL,
    NOAA_BASE_URL,
    NOAA_TIDES_BASE_URL,
    STORMGLASS_API_KEY,
    STORMGLASS_BASE_URL,
)
from utils.constants import PARAM_DESCRIPTIONS
from database.models import StormglassEntry
import streamlit as st
import requests


# ------------------ OpenWeather ------------------



def get_openweather_combined(lat, lon, api_key):
    endpoints = {
        "weather": "https://api.openweathermap.org/data/2.5/weather",
        "forecast": "https://api.openweathermap.org/data/2.5/forecast",
        "daily": "https://api.openweathermap.org/data/2.5/forecast/daily"
    }
    results = {}
    for name, url in endpoints.items():
        params = {"lat": lat, "lon": lon, "appid": api_key, "units": "metric"}
        try:
            resp = requests.get(url, params=params)
            resp.raise_for_status()
            results[name] = resp.json()
        except Exception as e:
            results[name] = {"error": str(e)}
    return results


def flatten_json(prefix, obj, rows, descriptions, data_type, time=None):
    if isinstance(obj, dict):
        for k, v in obj.items():
            new_prefix = f"{prefix}.{k}" if prefix else k
            flatten_json(new_prefix, v, rows, descriptions, data_type, time)
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            new_prefix = f"{prefix}[{i}]"
            flatten_json(new_prefix, item, rows, descriptions, data_type, time)
    else:
        desc = descriptions.get(prefix, "No description available")
        rows.append([time, data_type, prefix, obj, desc])


def build_openweather_rows(data, descriptions):
    rows = []

    # Current
    current = data.get("weather", {})
    if "error" not in current and current:
        time = datetime.utcfromtimestamp(current.get("dt")).isoformat()
        flatten_json("", current, rows, descriptions, "Current", time)

    # Forecast (3-hourly)
    forecast = data.get("forecast", {})
    if "error" not in forecast and "list" in forecast:
        for entry in forecast["list"][:24]:  # first 24 entries (~3 days)
            time = datetime.utcfromtimestamp(entry.get("dt")).isoformat()
            flatten_json("", entry, rows, descriptions, "Forecast", time)

    # Daily forecast
    daily = data.get("daily", {})
    if "error" not in daily and "list" in daily:
        for entry in daily["list"][:7]:  # first 7 days
            time = datetime.utcfromtimestamp(entry.get("dt")).isoformat()
            flatten_json("", entry, rows, descriptions, "Daily", time)

    return rows

# ------------------ NOAA ------------------

def get_noaa_marine_forecast(lat, lon):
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

# ------------------ Stormglass Weather ------------------

def get_stormglass(lat, lon, days=7):
    headers = {"Authorization": STORMGLASS_API_KEY}
    start = datetime.utcnow().replace(minute=0, second=0, microsecond=0)
    end = start + timedelta(days=days)

    params = (
        "airTemperature,airTemperature80m,airTemperature100m,airTemperature1000hpa,"
        "airTemperature800hpa,airTemperature500hpa,airTemperature200hpa,"
        "pressure,cloudCover,currentDirection,currentSpeed,dewPointTemperature,"
        "gust,humidity,iceCover,precipitation,rain,snow,graupel,snowAlbedo,"
        "snowDepth,seaIceThickness,seaLevel,swellDirection,swellHeight,swellPeriod,"
        "secondarySwellPeriod,secondarySwellDirection,secondarySwellHeight,"
        "visibility,waterTemperature,surfaceTemperature,waveDirection,waveHeight,"
        "wavePeriod,windWaveDirection,windWaveHeight,windWavePeriod,"
        "windDirection,windDirection20m,windDirection30m,windDirection40m,"
        "windDirection50m,windDirection80m,windDirection100m,windDirection1000hpa,"
        "windDirection800hpa,windDirection500hpa,windDirection200hpa,"
        "windSpeed,windSpeed20m,windSpeed30m,windSpeed40m,windSpeed50m,"
        "windSpeed80m,windSpeed100m,windSpeed1000hpa,windSpeed800hpa,"
        "windSpeed500hpa,windSpeed200hpa"
    )

    url = f"{STORMGLASS_BASE_URL}/weather/point"
    query = {"lat": lat, "lng": lon, "params": params,
             "start": start.isoformat(), "end": end.isoformat()}

    try:
        response = requests.get(url, headers=headers, params=query)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ------------------ Stormglass Bio ------------------

def get_stormglass_bio(lat, lon, days=7):
    headers = {"Authorization": STORMGLASS_API_KEY}
    start = datetime.utcnow().replace(minute=0, second=0, microsecond=0)
    end = start + timedelta(days=days)

    BIO_PARAMS = [
        "chlorophyll","iron","nitrate","phyto","oxygen","ph","phytoplankton",
        "phosphate","silicate","salinity",
        "soilMoisture","soilMoisture10cm","soilMoisture40cm","soilMoisture100cm",
        "soilTemperature","soilTemperature10cm","soilTemperature40cm","soilTemperature100cm"
    ]

    params = ",".join(BIO_PARAMS)

    url = f"{STORMGLASS_BASE_URL}/bio/point"
    query = {"lat": lat, "lng": lon, "params": params,
             "start": start.isoformat(), "end": end.isoformat()}

    try:
        response = requests.get(url, headers=headers, params=query)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ------------------ Stormglass Tide ------------------

def get_stormglass_tide_extremes(lat, lon, days=2):
    headers = {"Authorization": STORMGLASS_API_KEY}
    start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    end = start + timedelta(days=days)
    url = f"{STORMGLASS_BASE_URL}/tide/extremes/point"
    query = {"lat": lat, "lng": lon, "start": int(start.timestamp()), "end": int(end.timestamp()), "datum": "MSL"}
    try:
        response = requests.get(url, headers=headers, params=query)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

def get_stormglass_tide_sealevel(lat, lon, days=2):
    headers = {"Authorization": STORMGLASS_API_KEY}
    start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    end = start + timedelta(days=days)
    url = f"{STORMGLASS_BASE_URL}/tide/sea-level/point"
    query = {"lat": lat, "lng": lon, "start": int(start.timestamp()), "end": int(end.timestamp()), "datum": "MSL"}
    try:
        response = requests.get(url, headers=headers, params=query)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}
    
def get_stormglass_tide_stations():
    """Fetch all available tide stations globally."""
    headers = {"Authorization": STORMGLASS_API_KEY}
    url = f"{STORMGLASS_BASE_URL}/tide/stations"

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}


def get_stormglass_tide_stations_area(top_lat, top_lng, bottom_lat, bottom_lng):
    """
    Fetch tide stations within a defined geographic area.
    Box format: lat,lng:lat,lng (top-right : bottom-left)
    """
    headers = {"Authorization": STORMGLASS_API_KEY}
    url = f"{STORMGLASS_BASE_URL}/tide/stations/area"
    box = f"{top_lat},{top_lng}:{bottom_lat},{bottom_lng}"
    query = {"box": box}

    try:
        response = requests.get(url, headers=headers, params=query)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ------------------ Stormglass Astronomy ------------------

def get_stormglass_astronomy(lat, lon, days=7):
    headers = {"Authorization": STORMGLASS_API_KEY}
    start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    end = start + timedelta(days=days)
    url = f"{STORMGLASS_BASE_URL}/astronomy/point"
    query = {"lat": lat, "lng": lon, "start": int(start.timestamp()), "end": int(end.timestamp())}
    try:
        response = requests.get(url, headers=headers, params=query)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ------------------ Stormglass Solar ------------------

def get_stormglass_solar(lat, lon, days=7):
    headers = {"Authorization": STORMGLASS_API_KEY}
    start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    end = start + timedelta(days=days)
    params = "time, uvIndex,solarDownwardRadiationFlux,surfaceNetShortwaveRadiationDownwardsFlux"
    url = f"{STORMGLASS_BASE_URL}/solar/point"
    query = {"lat": lat, "lng": lon, "params": params,
             "start": int(start.timestamp()), "end": int(end.timestamp())}
    try:
        response = requests.get(url, headers=headers, params=query)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ------------------ Stormglass Elevation ------------------

def get_stormglass_elevation(lat, lon):
    headers = {"Authorization": STORMGLASS_API_KEY}
    url = f"{STORMGLASS_BASE_URL}/elevation/point"
    query = {"lat": lat, "lng": lon}
    try:
        response = requests.get(url, headers=headers, params=query)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ------------------ Availability Helper ------------------

def check_api_data_availability(session_id, db):
    return {
        "openweather": db.query(OpenWeather).filter_by(session_id=session_id).count() > 0,
        "stormglass": db.query(StormglassEntry).filter_by(session_id=session_id).count() > 0,
        "noaa": db.query(NOAA).filter_by(session_id=session_id).count() > 0,
    }

def check_openapi_data_availability(session_id, db):
    return {
        "openweather": db.query(OpenWeather).filter_by(session_id=session_id).count() > 0,
    }


def save_stormglass_data(session_id, api_data, db_session):
    for hour in api_data.get("hours", []):
        time = hour.get("time")
        for key, val in hour.items():
            if key != "time" and isinstance(val, dict) and "sg" in val:
                entry = StormglassEntry(
                    session_id=session_id,
                    timestamp=time,
                    data_type="Weather",
                    parameter=key,
                    value=val["sg"],
                    unit="°C" if "Temperature" in key else None,
                    description=PARAM_DESCRIPTIONS.get(key, "No description available")
                )
                db_session.add(entry)
    db_session.commit()


# Utility: check API connection
def check_api_connection(api_func, lat, lon):
    try:
        data = api_func(lat, lon)
        return "green" if "data" in data or "hours" in data else "red"
    except Exception:
        return "red"


# CSS for colored buttons
def colored_button(label, color_key):
    colors = {
        "green": "#4CAF50",
        "orange": "#FF9800",
        "red": "#F44336"
    }
    color = colors.get(color_key, "#9E9E9E")
    st.markdown(
        f"""
        <style>
        div[data-testid="stButton"] > button {{
            background-color: {color};
            color: white;
            font-weight: bold;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
    return st.button(label)

def api_status_indicator(api_func, lat, lon):
    try:
        data = api_func(lat, lon)
        if "data" in data or "hours" in data:
            color = "#4CAF50"  # green
            status = "API Connected"
        else:
            color = "#F44336"  # red
            status = "No API Connection"
    except Exception:
        color = "#F44336"
        status = "No API Connection"

    st.markdown(
        f"<div style='background:{color};color:white;padding:6px;border-radius:4px;width:200px;text-align:center;'>"
        f"{status}</div>",
        unsafe_allow_html=True
    )
    return status == "API Connected"