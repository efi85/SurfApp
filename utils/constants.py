# Preset descriptions for parameters
PARAM_DESCRIPTIONS = {
    # --- General ---
    "time": "Timestamp in UTC",

    # --- Weather / Atmosphere ---
    "airTemperature": "Air temperature at 2m above ground in °C",
    "airTemperature80m": "Air temperature at 80m above ground in °C",
    "airTemperature100m": "Air temperature at 100m above ground in °C",
    "airTemperature1000hpa": "Air temperature at 1000 hPa pressure level in °C",
    "airTemperature800hpa": "Air temperature at 800 hPa pressure level in °C",
    "airTemperature500hpa": "Air temperature at 500 hPa pressure level in °C",
    "airTemperature200hpa": "Air temperature at 200 hPa pressure level in °C",
    "pressure": "Air pressure in hPa",
    "cloudCover": "Total cloud coverage in percent",
    "dewPointTemperature": "Dew point temperature at 2m above ground in °C",
    "humidity": "Relative humidity in percent",
    "gust": "Wind gust speed in m/s",
    "precipitation": "Mean precipitation in mm/h",
    "rain": "Rainfall rate in mm/h",
    "snow": "Snowfall rate in mm/h",
    "graupel": "Graupel precipitation rate in mm/h",
    "snowAlbedo": "Reflectivity of snow cover (0–1)",
    "snowDepth": "Depth of snow in meters",
    "surfaceTemperature": "Surface temperature in °C",

    # --- Ice / Sea ---
    "iceCover": "Fraction of sea covered by ice (0–1)",
    "seaIceThickness": "Thickness of sea ice in meters",
    "seaLevel": "Sea level relative to mean sea level",

    # --- Ocean / Waves ---
    "currentDirection": "Direction of ocean current (0° = north)",
    "currentSpeed": "Speed of ocean current in m/s",
    "swellDirection": "Direction of swell waves (0° = north)",
    "swellHeight": "Height of swell waves in meters",
    "swellPeriod": "Period of swell waves in seconds",
    "secondarySwellDirection": "Direction of secondary swell waves (0° = north)",
    "secondarySwellHeight": "Height of secondary swell waves in meters",
    "secondarySwellPeriod": "Period of secondary swell waves in seconds",
    "waveDirection": "Direction of combined wind + swell waves (0° = north)",
    "waveHeight": "Significant height of combined wind + swell waves in meters",
    "wavePeriod": "Period of combined wind + swell waves in seconds",
    "windWaveDirection": "Direction of wind waves (0° = north)",
    "windWaveHeight": "Height of wind waves in meters",
    "windWavePeriod": "Period of wind waves in seconds",
    "waterTemperature": "Sea water temperature in °C",
    "visibility": "Horizontal visibility in km",

    # --- Wind ---
    "windDirection": "Wind direction at 10m above ground (0° = north)",
    "windDirection20m": "Wind direction at 20m above ground (0° = north)",
    "windDirection30m": "Wind direction at 30m above ground (0° = north)",
    "windDirection40m": "Wind direction at 40m above ground (0° = north)",
    "windDirection50m": "Wind direction at 50m above ground (0° = north)",
    "windDirection80m": "Wind direction at 80m above ground (0° = north)",
    "windDirection100m": "Wind direction at 100m above ground (0° = north)",
    "windDirection1000hpa": "Wind direction at 1000 hPa pressure level",
    "windDirection800hpa": "Wind direction at 800 hPa pressure level",
    "windDirection500hpa": "Wind direction at 500 hPa pressure level",
    "windDirection200hpa": "Wind direction at 200 hPa pressure level",
    "windSpeed": "Wind speed at 10m above ground in m/s",
    "windSpeed20m": "Wind speed at 20m above ground in m/s",
    "windSpeed30m": "Wind speed at 30m above ground in m/s",
    "windSpeed40m": "Wind speed at 40m above ground in m/s",
    "windSpeed50m": "Wind speed at 50m above ground in m/s",
    "windSpeed80m": "Wind speed at 80m above ground in m/s",
    "windSpeed100m": "Wind speed at 100m above ground in m/s",
    "windSpeed1000hpa": "Wind speed at 1000 hPa pressure level in m/s",
    "windSpeed800hpa": "Wind speed at 800 hPa pressure level in m/s",
    "windSpeed500hpa": "Wind speed at 500 hPa pressure level in m/s",
    "windSpeed200hpa": "Wind speed at 200 hPa pressure level in m/s",

    # --- Bio / Ocean chemistry ---
    "chlorophyll": "Mass concentration of chlorophyll a in sea water",
    "iron": "Mole concentration of dissolved iron in sea water",
    "nitrate": "Mole concentration of nitrate in sea water",
    "phyto": "Net primary production of biomass (carbon) in sea water",
    "oxygen": "Mole concentration of dissolved oxygen in sea water",
    "ph": "Sea water pH (total scale)",
    "phytoplankton": "Mole concentration of phytoplankton (carbon) in sea water",
    "phosphate": "Mole concentration of phosphate in sea water",
    "silicate": "Mole concentration of silicate in sea water",
    "salinity": "Sea water salinity in per mille",

    # --- Soil ---
    "soilMoisture": "Volumetric soil moisture at 0–10 cm depth",
    "soilMoisture10cm": "Volumetric soil moisture at 10–40 cm depth",
    "soilMoisture40cm": "Volumetric soil moisture at 40–100 cm depth",
    "soilMoisture100cm": "Volumetric soil moisture at 100–200 cm depth",
    "soilTemperature": "Soil temperature at 0–10 cm depth",
    "soilTemperature10cm": "Soil temperature at 10–40 cm depth",
    "soilTemperature40cm": "Soil temperature at 40–100 cm depth",
    "soilTemperature100cm": "Soil temperature at 100–200 cm depth",

    # --- Astronomy ---
    "sunrise": "Moment sun appears above the horizon",
    "sunset": "Moment sun is over the horizon",
    "moonrise": "Moment moon appears above the horizon",
    "moonset": "Moment moon disappears below the horizon",
    "moonFraction": "Fraction of moon illuminated (0–1)",
    "moonPhase": "Phase of the moon (new, quarter, full)",

    # --- Solar ---
    "uvIndex": "Ultraviolet radiation exposure risk",
    "solarDownwardRadiationFlux": "Solar radiation reaching ground/sea level",
    "surfaceNetShortwaveRadiationDownwardsFlux": "Net shortwave radiation flux at surface",

    # --- Elevation ---
    "elevation": "Elevation above mean sea level in meters",

    # --- Tide Station Metadata ---
    "stationName": "Nearest tide station providing data",
    "stationLat": "Latitude of tide station",
    "stationLng": "Longitude of tide station",
    "stationSource": "Owner/source of tide station",
    "stationDistance": "Distance from location to tide station in km",
}

OPENWEATHER_PARAM_DESCRIPTIONS = {
    # Coordinates
    "coord.lon": "Longitude of the location",
    "coord.lat": "Latitude of the location",

    # Weather conditions
    "weather.id": "Weather condition ID",
    "weather.main": "Group of weather parameters (Rain, Snow, Clouds etc.)",
    "weather.description": "Weather condition description",
    "weather.icon": "Weather icon ID",

    # Main block
    "main.temp": "Temperature in °C",
    "main.feels_like": "Feels like temperature in °C",
    "main.pressure": "Atmospheric pressure (hPa)",
    "main.humidity": "Humidity (%)",
    "main.temp_min": "Minimum observed temperature (°C)",
    "main.temp_max": "Maximum observed temperature (°C)",
    "main.sea_level": "Atmospheric pressure at sea level (hPa)",
    "main.grnd_level": "Atmospheric pressure at ground level (hPa)",

    # Wind
    "wind.speed": "Wind speed (m/s)",
    "wind.deg": "Wind direction (degrees)",
    "wind.gust": "Wind gust (m/s)",

    # Clouds
    "clouds.all": "Cloudiness (%)",

    # Rain / Snow
    "rain.1h": "Rain volume for last 1 hour (mm)",
    "snow.1h": "Snow volume for last 1 hour (mm)",

    # Visibility
    "visibility": "Visibility (m)",

    # System info
    "sys.type": "Internal parameter",
    "sys.id": "Internal parameter",
    "sys.message": "Internal parameter",
    "sys.country": "Country code (GB, JP etc.)",
    "sys.sunrise": "Sunrise time (UTC)",
    "sys.sunset": "Sunset time (UTC)",

    # Metadata
    "timezone": "Shift in seconds from UTC",
    "id": "City ID",
    "name": "City name",
    "cod": "Internal parameter",

    # Forecast city block
    "city.id": "City ID",
    "city.name": "City name",
    "city.coord.lon": "City longitude",
    "city.coord.lat": "City latitude",
    "city.country": "Country code",
    "city.timezone": "Shift in seconds from UTC",
    "city.sun.rise": "City sunrise time",
    "city.sun.set": "City sunset time",

    # Temperature block (XML/forecast formats)
    "temperature.value": "Temperature value",
    "temperature.min": "Minimum temperature",
    "temperature.max": "Maximum temperature",
    "temperature.unit": "Temperature unit (Celsius, Kelvin, Fahrenheit)",

    # Feels like
    "feels_like.value": "Feels like temperature",
    "feels_like.unit": "Temperature unit",

    # Humidity
    "humidity.value": "Humidity value",
    "humidity.unit": "Humidity unit (%)",

    # Pressure
    "pressure.value": "Pressure value",
    "pressure.unit": "Pressure unit (hPa)",

    # Wind (nested forecast formats)
    "wind.speed.value": "Wind speed value",
    "wind.speed.unit": "Wind speed unit",
    "wind.speed.name": "Type of wind",
    "wind.direction.value": "Wind direction (degrees)",
    "wind.direction.code": "Wind direction code (N, S, WSW etc.)",
    "wind.direction.name": "Full name of wind direction",

    # Clouds (nested forecast formats)
    "clouds.value": "Cloudiness value",
    "clouds.name": "Cloudiness description",

    # Visibility (nested forecast formats)
    "visibility.value": "Visibility value (m)",

    # Precipitation
    "precipitation.value": "Precipitation value (mm)",
    "precipitation.mode": "Precipitation mode (rain, snow, none)",

    # Weather (nested forecast formats)
    "weather.number": "Weather condition ID",
    "weather.value": "Weather condition name",
    "weather.icon": "Weather icon ID",

    # Last update
    "lastupdate.value": "Last time data was updated"
}