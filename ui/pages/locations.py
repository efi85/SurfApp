import streamlit as st
from datetime import datetime
import folium
from streamlit_folium import st_folium
import pandas as pd
from utils.functions import *
from database.connection import *
from utils.constants import *

def show():
    st.title("📍 Surf Locations")

    # Folium map
    m = folium.Map(location=[-34.105, 18.470], zoom_start=8)
    folium.LatLngPopup().add_to(m)
    clicked = st_folium(m, width="100%", height=500)

    if clicked and "last_clicked" in clicked and clicked["last_clicked"]:
        lat = clicked["last_clicked"]["lat"]
        lon = clicked["last_clicked"]["lng"]
        st.success(f"Selected coordinates: {lat}, {lon}")

        # DB status
        db_status = check_db_connection(sqlite_engine)
        if colored_button("Log Surf", db_status):
            # Save data if button clicked
            st.success("Database connection works!")    
     
        if "openrows" not in st.session_state:
            st.session_state.openrows = []
        if "stormrows" not in st.session_state:
            st.session_state.stormrows = []

        # Tabs: Stormglass unified + NOAA
        tab0, tab1, tab2 = st.tabs(["Openweather", "Stormglass Data", "NOAA"])

        # --- Openweather Data ---
        with tab0:
            st.subheader("OpenWeather Data")
            if colored_button("Openweather API Status", check_api_connection(get_openweather_combined, lat, lon)):
                st.success("Openweather API is reachable!")
                opendata = get_openweather_combined(lat, lon, OPENWEATHER_API_KEY)
                openrows = build_openweather_rows(opendata, OPENWEATHER_PARAM_DESCRIPTIONS)
                st.session_state.openrows = openrows   # <-- persist here

            if st.session_state.openrows:
                opendf = pd.DataFrame(st.session_state.openrows, columns=["Time","Data Type","Parameter","Value","Description"])
                st.dataframe(opendf)
            else:
                st.error("No OpenWeather data available.")


        # --- Stormglass Unified Data ---
        with tab1:
            st.subheader("Stormglass Data (Unified Table)")
            rows = []
            # API status
            api_status = check_api_connection(get_stormglass, lat, lon)
            if colored_button("Stormglass API Status", api_status):
                st.success("Stormglass API is reachable!")

                # Weather
                sg_weather = get_stormglass(lat, lon)
                if "hours" in sg_weather:
                    for hour in sg_weather["hours"][:24]:
                        time = hour.get("time")
                        for key, val in hour.items():
                            if key != "time" and isinstance(val, dict) and "sg" in val:
                                rows.append([
                                    time, "Weather", key, val["sg"],
                                    PARAM_DESCRIPTIONS.get(key, "No description available")
                                ])

                # Bio
                sg_bio = get_stormglass_bio(lat, lon)
                if "data" in sg_bio:
                    for hour in sg_bio["data"][:24]:
                        time = hour.get("time")
                        for key, val in hour.items():
                            if key != "time" and isinstance(val, dict) and "sg" in val:
                                rows.append([
                                    time, "Bio", key, val["sg"],
                                    PARAM_DESCRIPTIONS.get(key, "No description available")
                                ])

                # Tide extremes
                tide_ext = get_stormglass_tide_extremes(lat, lon)
                if "data" in tide_ext:
                    for entry in tide_ext["data"]:
                        rows.append([
                            entry["time"], "Tide", entry["type"], entry["height"],
                            f"{entry['type'].capitalize()} tide height."
                        ])

                # Tide stations (global list)
                stations = get_stormglass_tide_stations()
                if "data" in stations:
                    for s in stations["data"]:
                        rows.append([
                            datetime.utcnow().isoformat(), "Tide Station", s["name"],
                            f"Lat: {s['lat']}, Lng: {s['lng']}",
                            f"Source: {s['source']}"
                        ])
                else:
                    rows.append([
                        datetime.utcnow().isoformat(), "Tide Station", "Error", None,
                        stations.get("error", "No station data available")
                    ])

                # Tide stations (area request around clicked point)
                stations = get_stormglass_tide_stations_area(lat+0.5, lon+0.5, lat-0.5, lon-0.5)
                if "data" in stations:
                    for s in stations["data"]:
                        rows.append([
                            datetime.utcnow().isoformat(), "Tide Station", s["name"],
                            f"Lat: {s['lat']}, Lng: {s['lng']}",
                            f"Source: {s['source']}"
                        ])


                # Astronomy
                astro = get_stormglass_astronomy(lat, lon)
                if "data" in astro:
                    for day in astro["data"]:
                        for param in ["sunrise", "sunset", "moonrise", "moonset"]:
                            if day.get(param):
                                rows.append([
                                    day["time"], "Astronomy", param, day[param],
                                    PARAM_DESCRIPTIONS.get(param, "No description available")
                                ])

                # Solar
                solar = get_stormglass_solar(lat, lon)
                if "data" in solar:
                    for hour in solar["data"][:24]:
                        time = hour.get("time")
                        for key in ["uvIndex", "solarDownwardRadiationFlux", "surfaceNetShortwaveRadiationDownwardsFlux"]:
                            if key in hour and isinstance(hour[key], dict) and "sg" in hour[key]:
                                rows.append([
                                    time, "Solar", key, hour[key]["sg"],
                                    PARAM_DESCRIPTIONS.get(key, "No description available")
                                ])

                # Elevation
                elevation = get_stormglass_elevation(lat, lon)
                if "data" in elevation:
                    rows.append([
                        datetime.utcnow().isoformat(), "Elevation", "elevation", elevation["data"]["elevation"],
                        PARAM_DESCRIPTIONS.get("elevation", "No description available")
                    ])

                # Display unified table
                st.session_state.stormrows = rows

            if st.session_state.stormrows:
                df = pd.DataFrame(st.session_state.stormrows, columns=["Time","Data Type","Parameter","Value","Description"])
                st.dataframe(df)
            else:
                st.error("No Stormglass data available.")


        # --- NOAA ---
        with tab2:

            # NOAPI status
            noapi_status = check_api_connection(get_noaa_marine_forecast, lat, lon)
            if colored_button("NOAA API Status", noapi_status):
                st.success("NOAA API is reachable!")

                st.subheader("NOAA Data")
                forecast, temp = get_noaa_marine_forecast(lat, lon)
                if "Error" in forecast and "Data Unavailable" in forecast:
                    st.warning("NOAA data is only available for U.S. locations.")
                else:
                    st.write(f"Forecast: {forecast}")
                    st.write(f"Temperature: {temp}")

                tides = get_noaa_tides("9410170")  # Example station
                if isinstance(tides, list):
                    for tide in tides[:3]:
                        st.write(f"{tide['t']} - {tide['type']}")
                else:
                    st.error(tides)
