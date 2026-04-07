# ui/themes.py
import streamlit as st

THEMES = {
    "Sandy": {
        "background": "#F5F0E8",
        "text": "#0A1A2F",
        "accent": "#FF6F61",
        "font": "serif"
    },
    "Ocean": {
        "background": "#1E2A38",
        "text": "#E0F2F1",
        "accent": "#26A69A",
        "font": "sans-serif"
    },
    "Cyber Surf": {
        "background": "#030C1A",
        "text": "#00F5FF",
        "accent": "#FF3366",
        "font": "monospace"
    }
}

def apply_theme(theme_name: str):
    """Inject CSS for the selected theme."""
    theme = THEMES.get(theme_name, THEMES["Sandy"])
    css = f"""
    <style>
        body {{
            background-color: {theme['background']};
            color: {theme['text']};
            font-family: {theme['font']};
        }}
        h1, h2, h3, h4, h5 {{
            color: {theme['accent']};
        }}
        .stButton>button {{
            background-color: {theme['accent']};
            color: white;
        }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)