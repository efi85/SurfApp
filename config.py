import os
from dotenv import load_dotenv

load_dotenv()


OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
STORMGLASS_API_KEY = os.getenv("STORMGLASS_API_KEY")
MAPBOX_API_KEY = os.getenv("MAPBOX_API_KEY")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5"
NOAA_BASE_URL = "https://api.weather.gov"
NOAA_TIDES_BASE_URL = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter"
STORMGLASS_BASE_URL = "https://api.stormglass.io/v2/weather/point"