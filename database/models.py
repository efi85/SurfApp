# database/models.py
from sqlalchemy import Column, Integer, String, Float, Text, Date, ForeignKey, Boolean, DateTime
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class Location(Base):
    __tablename__ = "locations"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)        # length added
    country = Column(String(100), nullable=False)     # length added
    region = Column(String(100))                      # length added
    description = Column(Text)
    wave_type = Column(String(50))                    # length added
    difficulty = Column(String(50))                   # length added
    best_season = Column(String(50))                  # length added
    latitude = Column(Float)
    longitude = Column(Float)
    is_favorite = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)

    sessions = relationship("Session", back_populates="location")
    predictions = relationship("Prediction", back_populates="location")

class Session(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True)
    location_id = Column(Integer, ForeignKey("locations.id"))
    date = Column(Date, nullable=False)
    duration = Column(Integer)
    wave_height = Column(Float)
    rating = Column(Integer)
    crowd_level = Column(String(50))                  # length added
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)

    location = relationship("Location", back_populates="sessions")
    openweather_entries = relationship("OpenWeather", back_populates="session")
    stormglass_entries = relationship("StormglassEntry", back_populates="session")
    noaa_entries = relationship("NOAA", back_populates="session")

class Prediction(Base):
    __tablename__ = "predictions"
    id = Column(Integer, primary_key=True)
    location_id = Column(Integer, ForeignKey("locations.id"))
    date = Column(Date, nullable=False)
    swell_height = Column(Float)
    condition_rating = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)

    location = relationship("Location", back_populates="predictions")

# --- OpenWeather Data ---
class OpenWeather(Base):
    __tablename__ = "openweather"
    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(Integer, ForeignKey("sessions.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)

    temperature = Column(Float)
    feels_like = Column(Float)
    humidity = Column(Integer)
    pressure = Column(Integer)
    wind_speed = Column(Float)
    wind_direction = Column(Integer)
    clouds = Column(Integer)
    description = Column(String(255))

    # Relationship
    session = relationship("Session", back_populates="openweather_entries")


class StormglassEntry(Base):
    __tablename__ = "stormglass_entries"
    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(Integer, ForeignKey("sessions.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)

    data_type = Column(String(50))     # Weather, Bio, Tide, etc.
    parameter = Column(String(100))    # e.g. airTemperature80m
    value = Column(Float)              # numeric values
    unit = Column(String(20))          # °C, m/s, etc.
    description = Column(Text)         # preset explanation

    session = relationship("Session", back_populates="stormglass_entries")
    


# --- NOAA Data ---
class NOAA(Base):
    __tablename__ = "noaa"
    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(Integer, ForeignKey("sessions.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)

    forecast_text = Column(Text)
    temperature = Column(Float)
    tide_time = Column(DateTime)
    tide_type = Column(String(50))

    # Relationship
    session = relationship("Session", back_populates="noaa_entries")
    
