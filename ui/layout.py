import streamlit as st
from database.connection import check_sqlite, check_mysql, MySQLSession
from database.sync import sync_sqlite_to_mysql
from database.models import Location, Session, Prediction
import datetime

def sidebar():
    st.sidebar.header("Controls")

    # Navigation dropdown (selectbox only)
    page = st.sidebar.selectbox(
        "Navigate",
        ["Dashboard", "Locations", "Sessions", "Predictions", "Weather", "Settings"]
    )

    # Database status
    sqlite_status = check_sqlite()
    mysql_status = check_mysql()
    st.sidebar.write("SQLite Status:", "🟢 OK" if sqlite_status else "🔴 Error")
    st.sidebar.write("MySQL Status:", "🟢 OK" if mysql_status else "🔴 Error")

    # Sync button
    if st.sidebar.button("Sync Now"):
        if sqlite_status and mysql_status:
            try:
                sync_sqlite_to_mysql()
                last_sync = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                st.sidebar.success(f"Last Sync: {last_sync}")

                # Fetch synced data from MySQL
                db = MySQLSession()
                locations = db.query(Location).count()
                sessions = db.query(Session).count()
                predictions = db.query(Prediction).count()
                db.close()

                st.success("Sync completed successfully!")

                with st.expander("View Sync Results"):
                    st.table({
                        "Locations": [locations],
                        "Sessions": [sessions],
                        "Predictions": [predictions],
                        "Weather Data": ["N/A"]  # placeholder until weather sync
                    })
            except Exception as e:
                st.sidebar.error(f"Sync failed: {e}")
        else:
            st.sidebar.error("Cannot sync — one or both databases are not healthy.")

    return page