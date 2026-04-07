# ui/dashboard.py
import streamlit as st
from utils import charts
from database.connection import SQLiteSession
from database.models import Session, Location


def show():
    st.header("Dashboard")

    # Stats row
    db = SQLiteSession()
    total_sessions = db.query(Session).count()
    avg_rating = db.query(Session).with_entities(Session.rating).all()
    avg_rating_value = sum(r[0] for r in avg_rating) / len(avg_rating) if avg_rating else 0
    total_locations = db.query(Location).count()
    db.close()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Sessions", total_sessions)
    col2.metric("Total Hours", "—")  # placeholder until you add duration logic
    col3.metric("Average Rating", f"{avg_rating_value:.1f} ⭐")
    col4.metric("Total Locations", total_locations)


    # Charts
    st.subheader("Wave Height Trend")
    st.line_chart(charts.wave_height_trend().set_index("Date"))

    st.subheader("Rating Trend")
    st.line_chart(charts.rating_trend().set_index("Date"))



    # Tables
    st.subheader("Recent Sessions")
    st.table([
        {"Location": "Pipeline", "Date": "2026-04-01", "Wave Height": "6 ft", "Rating": 5, "Crowd": "Moderate"},
        {"Location": "Trestles", "Date": "2026-03-28", "Wave Height": "4 ft", "Rating": 4, "Crowd": "Quiet"},
    ])

    st.subheader("Top Locations")
    st.table([
        {"Location": "Pipeline", "Sessions": 8, "Avg Rating": 4.8},
        {"Location": "Hossegor", "Sessions": 5, "Avg Rating": 4.5},
    ])