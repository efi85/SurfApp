from database.connection import SQLiteSession
from database.models import Location, Session, Prediction

db = SQLiteSession()
print("Locations:", db.query(Location).count())
print("Sessions:", db.query(Session).count())
print("Predictions:", db.query(Prediction).count())
db.close()