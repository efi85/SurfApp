# database/sync.py
from database.connection import SQLiteSession, MySQLSession
from database.models import Location, Session, Prediction

def sync_sqlite_to_mysql():
    sqlite_db = SQLiteSession()
    mysql_db = MySQLSession()

    try:
        # --- Sync Locations ---
        sqlite_locations = sqlite_db.query(Location).all()
        id_map = {}  # map sqlite_id -> mysql_id

        print("Syncing locations...")
        print("Found", len(sqlite_locations), "locations in SQLite")


        for loc in sqlite_locations:

            print("Syncing locations 2...")
            print("Found", len(sqlite_locations), "locations in SQLite")

            existing = mysql_db.query(Location).filter_by(name=loc.name).first()
            if not existing:

                print("Syncing locations 3 ...")
                print("Found", len(sqlite_locations), "locations in SQLite")

                new_loc = Location(
                    name=loc.name,
                    country=loc.country,
                    region=loc.region,
                    description=loc.description,
                    wave_type=loc.wave_type,
                    difficulty=loc.difficulty,
                    best_season=loc.best_season,
                    latitude=loc.latitude,
                    longitude=loc.longitude,
                    is_favorite=loc.is_favorite,
                )
                mysql_db.add(new_loc)
                mysql_db.commit()
                id_map[loc.id] = new_loc.id
            else:
                print("Syncing locations 4...")
                print("Found", len(sqlite_locations), "locations in SQLite")

                id_map[loc.id] = existing.id

        # --- Sync Sessions ---
        sqlite_sessions = sqlite_db.query(Session).all()
        print("Syncing sessions...")
        print("Found", len(sqlite_sessions), "sessions in SQLite")

        for ses in sqlite_sessions:
            print("Syncing sessions 2...")
            print("Found", len(sqlite_sessions), "sessions in SQLite")

            mysql_loc_id = id_map.get(ses.location_id)
            if not mysql_loc_id:
                continue
            existing = mysql_db.query(Session).filter_by(date=ses.date, location_id=mysql_loc_id).first()
            if not existing:
                new_ses = Session(
                    location_id=mysql_loc_id,
                    date=ses.date,
                    duration=ses.duration,
                    wave_height=ses.wave_height,
                    rating=ses.rating,
                    crowd_level=ses.crowd_level,
                )
                mysql_db.add(new_ses)

        mysql_db.commit()

        # --- Sync Predictions ---
        sqlite_predictions = sqlite_db.query(Prediction).all()
        print("Syncing predictions...")
        print("Found", len(sqlite_predictions), "predictions in SQLite")

        for pred in sqlite_predictions:
            mysql_loc_id = id_map.get(pred.location_id)
            if not mysql_loc_id:
                continue
            existing = mysql_db.query(Prediction).filter_by(date=pred.date, location_id=mysql_loc_id).first()
            if not existing:
                new_pred = Prediction(
                    location_id=mysql_loc_id,
                    date=pred.date,
                    swell_height=pred.swell_height,
                    condition_rating=pred.condition_rating,
                )
                mysql_db.add(new_pred)

        mysql_db.commit()

        print("Sync complete: SQLite → MySQL")

    finally:
        sqlite_db.close()
        mysql_db.close()