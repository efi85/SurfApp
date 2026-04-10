import streamlit as st
from utils import auth
from database import connection
from ui import layout, themes
import ui.pages.dashboard as dashboard
import ui.pages.locations as locations
import ui.pages.sessions as sessions
import ui.pages.predictions as predictions
import ui.pages.weather as weather

# --- Login ---
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if auth.login(username, password):
            st.session_state.authenticated = True
        else:
            st.error("Invalid credentials")
    st.stop()

# --- Theme Selector ---
if "theme" not in st.session_state:
    st.session_state.theme = "Sandy"

theme_choice = st.sidebar.selectbox(
    "Theme", ["Sandy", "Ocean", "Cyber Surf"],
    index=["Sandy","Ocean","Cyber Surf"].index(st.session_state.theme)
)
st.session_state.theme = theme_choice
themes.apply_theme(st.session_state.theme)

# --- Status Bar ---
sqlite_status = connection.check_sqlite()
mysql_status = connection.check_mysql()
col1, col2 = st.columns(2)
col1.markdown(f"SQLite: {'🟢 Connected' if sqlite_status else '🔴 Offline'}")
col2.markdown(f"MySQL: {'🟢 Connected' if mysql_status else '🔴 Offline'}")

# --- Navigation (dropdown only, from layout) ---
page = layout.sidebar()

if page == "Dashboard":
    dashboard.show()
elif page == "Locations":
    locations.show()
elif page == "Sessions":
    sessions.show()
elif page == "Predictions":
    predictions.show()
elif page == "Weather":
    weather.show()
elif page == "Settings":
    st.write("Settings page coming soon...")