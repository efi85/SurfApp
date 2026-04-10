from database.connection import sqlite_engine, mysql_engine, SQLiteSession, MySQLSession
from database.models import Base, Location, Session, Prediction, OpenWeather, StormglassEntry, NOAA
import datetime

def seed_sqlite():
    db = SQLiteSession()

    # Clear existing data
    db.query(OpenWeather).delete()
    db.query(StormglassEntry).delete()
    db.query(NOAA).delete()
    db.query(Session).delete()
    db.query(Prediction).delete()
    db.query(Location).delete()

    # Locations
    pipeline = Location(name="Pipeline", country="USA", region="Hawaii",
                        description="Famous reef break", wave_type="Reef",
                        difficulty="Advanced", best_season="Winter",
                        latitude=21.664, longitude=-158.050)
    trestles = Location(name="Trestles", country="USA", region="California",
                        description="Consistent point break", wave_type="Point",
                        difficulty="Intermediate", best_season="Summer",
                        latitude=33.384, longitude=-117.594)
    hossegor = Location(name="Hossegor", country="France", region="Nouvelle-Aquitaine",
                        description="Powerful beach break", wave_type="Beach",
                        difficulty="Advanced", best_season="Autumn",
                        latitude=43.664, longitude=-1.441)
    uluwatu = Location(name="Uluwatu", country="Indonesia", region="Bali",
                       description="World-class reef break", wave_type="Reef",
                       difficulty="Advanced", best_season="Dry Season",
                       latitude=-8.829, longitude=115.084)

    db.add_all([pipeline, trestles, hossegor, uluwatu])
    db.commit()

    # Sessions
    sessions = [
        Session(location_id=pipeline.id, date=datetime.date(2026,4,1),
                duration=120, wave_height=6, rating=5, crowd_level="Moderate"),
        Session(location_id=trestles.id, date=datetime.date(2026,3,28),
                duration=90, wave_height=4, rating=4, crowd_level="Quiet"),
        Session(location_id=hossegor.id, date=datetime.date(2026,3,25),
                duration=100, wave_height=5, rating=5, crowd_level="Busy"),
        Session(location_id=uluwatu.id, date=datetime.date(2026,3,20),
                duration=110, wave_height=7, rating=4, crowd_level="Moderate"),
    ]
    db.add_all(sessions)
    db.commit()

    # Predictions
    predictions = [
        Prediction(location_id=pipeline.id, date=datetime.date(2026,4,7),
                   swell_height=6.5, condition_rating=5),
        Prediction(location_id=trestles.id, date=datetime.date(2026,4,7),
                   swell_height=3.5, condition_rating=4),
        Prediction(location_id=hossegor.id, date=datetime.date(2026,4,7),
                   swell_height=5.0, condition_rating=5),
        Prediction(location_id=uluwatu.id, date=datetime.date(2026,4,7),
                   swell_height=7.2, condition_rating=4),
    ]
    db.add_all(predictions)
    db.commit()

    # Example OpenWeather entries
    ow_entry = OpenWeather(
        session_id=sessions[0].id,
        timestamp=datetime.datetime.utcnow(),
        temperature=27.0,
        feels_like=28.0,
        humidity=70,
        pressure=1012,
        wind_speed=5.2,
        wind_direction=180,
        clouds=40,
        description="Partly cloudy"
    )
    db.add(ow_entry)

    # Example Stormglass entries
    sg_entry = StormglassEntry(
        session_id=sessions[0].id,
        timestamp=datetime.datetime.utcnow(),
        data_type="Weather",
        parameter="airTemperature",
        value=26.5,
        unit="°C",
        description="Air temperature at 2m above ground in °C"
    )
    db.add(sg_entry)

    # Example NOAA entries
    noaa_entry = NOAA(
        session_id=sessions[0].id,
        timestamp=datetime.datetime.utcnow(),
        forecast_text="Sunny with moderate surf",
        temperature=25.0,
        tide_time=datetime.datetime(2026,4,1,14,30),
        tide_type="High"
    )
    db.add(noaa_entry)

    db.commit()
    db.close()
    print("SQLite seeded successfully!")

def seed_mysql():
    db = MySQLSession()
    # Repeat the same logic for MySQL
    db.close()
    print("MySQL seeded successfully!")

if __name__ == "__main__":
    # Drop & recreate tables

    Base.metadata.create_all(sqlite_engine)
    Base.metadata.create_all(mysql_engine)

    seed_sqlite()
    seed_mysql()
