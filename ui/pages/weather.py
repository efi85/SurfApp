import streamlit as st
from utils.functions import get_noaa_marine_forecast, get_noaa_tides
from config import STORMGLASS_API_KEY, STORMGLASS_BASE_URL
import requests

def show():

    st.title("🌊 Surf Forecasts & Weather")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("OpenWeather")
        #data = get_weather(-34.105, 18.470)  # Muizenberg example
        #if isinstance(data, dict):
        #    st.write(f"Temp: {data['main']['temp']}°C")
        #    st.write(f"Conditions: {data['weather'][0]['description']}")
        #else:
        #    st.error(data)

    with col2:
        st.subheader("NOAA Forecast")
        #forecast, temp = get_noaa_marine_forecast(34.0259, -118.7798)  # Malibu example
        #st.write(forecast)
        #st.write(f"Temperature: {temp}°F")

    with col3:
        st.subheader("NOAA Tides")
        #tides = get_noaa_tides("9410170")  # San Diego Bay station
        #if isinstance(tides, list):
        #    for tide in tides[:3]:
         #       st.write(f"{tide['t']} - {tide['type']}")
        #else:
         #   st.error(tides)

    # Stormglass card
    st.subheader("Stormglass")
    #headers = {'Authorization': STORMGLASS_API_KEY}
    #url = f"{STORMGLASS_BASE_URL}?lat=-34.105&lng=18.470&params=swellHeight,waveHeight,windSpeed"
    #response = requests.get(url, headers=headers)
    #if response.status_code == 200:
     #   sg_data = response.json()
    #    st.write(f"Swell Height: {sg_data['hours'][0]['swellHeight']['sg']}m")
    #    st.write(f"Wave Height: {sg_data['hours'][0]['waveHeight']['sg']}m")
    #    st.write(f"Wind Speed: {sg_data['hours'][0]['windSpeed']['sg']} m/s")
    #else:
    #    st.error(f"Stormglass error: {response.status_code}")