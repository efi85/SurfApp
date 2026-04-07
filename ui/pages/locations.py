import streamlit as st
import folium
from streamlit_folium import st_folium
from utils.functions import get_weather, get_noaa_marine_forecast, get_noaa_tides, get_stormglass

def show():
    st.title("📍 Surf Locations")

    # Folium map
    m = folium.Map(location=[-34.105, 18.470], zoom_start=8)
    folium.LatLngPopup().add_to(m)
    clicked = st_folium(m, width=900, height=500)

    if clicked and "last_clicked" in clicked and clicked["last_clicked"]:
        lat = clicked["last_clicked"]["lat"]
        lon = clicked["last_clicked"]["lng"]
        st.success(f"Selected coordinates: {lat}, {lon}")

        # Tabs for APIs
        tab1, tab2, tab3 = st.tabs(["OpenWeather", "Stormglass", "NOAA"])

        # --- OpenWeather ---
        with tab1:
            st.subheader("OpenWeather Data")
            data = get_weather(lat, lon)
            if "main" in data:
                for key, value in data["main"].items():
                    st.write(f"**main.{key}**: {value}")
                for key, value in data["wind"].items():
                    st.write(f"**wind.{key}**: {value}")
                st.write(f"**clouds.all**: {data['clouds']['all']}")
            else:
                st.error(data.get("error", "No OpenWeather data"))

        # --- Stormglass ---
        with tab2:
            st.subheader("Stormglass Data")
            sg_data = get_stormglass(lat, lon)
            if "hours" in sg_data:
                first_hour = sg_data["hours"][0]
                for key, val in first_hour.items():
                    if isinstance(val, dict) and "sg" in val:
                        st.write(f"**{key}**: {val['sg']}")
            else:
                st.error(sg_data.get("error", "No Stormglass data"))

        # --- NOAA ---
        with tab3:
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