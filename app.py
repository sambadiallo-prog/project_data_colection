"""AutoScope Senegal - Streamlit app of the Data Collection exam project.

Run it with:  streamlit run app.py
"""
import streamlit as st

from src.config import APP_TITLE
from src.style import apply_style

st.set_page_config(page_title=APP_TITLE, page_icon="🚗", layout="wide", initial_sidebar_state="auto")
apply_style()

pages = [
    st.Page("app_pages/home.py", title="Home", url_path="home", icon=":material/home:", default=True),
    st.Page("app_pages/scrape.py", title="Scrape Data", url_path="scrape", icon=":material/travel_explore:"),
    st.Page("app_pages/download.py", title="Download Raw Data", url_path="download", icon=":material/download:"),
    st.Page("app_pages/dashboard.py", title="Dashboard", url_path="dashboard", icon=":material/monitoring:"),
    st.Page("app_pages/evaluate.py", title="Evaluate the App", url_path="evaluate", icon=":material/rate_review:"),
]

st.logo("assets/logo.svg", size="large", icon_image="assets/icon.svg")

nav = st.navigation(pages, position="sidebar")

with st.sidebar:
    st.markdown("""<div class="sb-foot">Sources: Dakar-Auto & Gaaraas<br>
        Scraping: Selenium · Web Scraper<br>Storage: SQLite<br>Data Collection exam project · 2026</div>""",
                unsafe_allow_html=True)

nav.run()
