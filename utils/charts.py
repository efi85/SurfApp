# utils/charts.py
import pandas as pd
from database.connection import SQLiteSession
from database.models import Session

def wave_height_trend():
    db = SQLiteSession()
    sessions = db.query(Session).order_by(Session.date).all()
    db.close()

    return pd.DataFrame({
        "Date": [s.date for s in sessions],
        "Wave Height (ft)": [s.wave_height for s in sessions]
    })

def rating_trend():
    db = SQLiteSession()
    sessions = db.query(Session).order_by(Session.date).all()
    db.close()

    return pd.DataFrame({
        "Date": [s.date for s in sessions],
        "Rating": [s.rating for s in sessions]
    })