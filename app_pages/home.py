import streamlit as st

from src.config import APP_SUBTITLE, APP_TITLE, SOURCES
from src.database import count_rows, read_table
from src.style import card, chips, fcfa, footer, hero, kpi, number, section, step

hero("Data Collection · Exam project", APP_TITLE,
     f"{APP_SUBTITLE}. Collect car listings from two Senegalese websites, download the raw data, "
     "explore a dashboard of the cleaned data and tell us what you think of the app.")


@st.cache_data(ttl=600, show_spinner=False)
def overview():
    stats = {}
    for key, src in SOURCES.items():
        df = read_table(src["table"])
        stats[key] = {
            "rows": len(df),
            "brands": df["brand"].nunique() if not df.empty else 0,
            "median_price": df["price"].median() if not df.empty else None,
        }
    return stats


stats = overview()
total = sum(s["rows"] for s in stats.values())
c1, c2, c3, c4 = st.columns(4)
with c1:
    kpi("Listings in the database", number(total), "cleaned with Selenium + pandas", accent=True)
with c2:
    kpi("Dakar-Auto listings", number(stats["dakar_auto"]["rows"]), f'{stats["dakar_auto"]["brands"]} brands')
with c3:
    kpi("Gaaraas listings", number(stats["gaaraas"]["rows"]), f'{stats["gaaraas"]["brands"]} brands')
with c4:
    kpi("Median price · Dakar-Auto", fcfa(stats["dakar_auto"]["median_price"]), "half of the cars cost less")

section("What you can do")
cols = st.columns(4)
features = [
    ("🔎", "Scrape data", "Pick a website and a number of pages: listings are collected and cleaned live with Selenium.", "blue", "app_pages/scrape.py", "Start scraping"),
    ("⬇️", "Download raw data", "Get the raw, uncleaned files collected with the Web Scraper Chrome extension.", "orange", "app_pages/download.py", "Get the files"),
    ("📊", "Dashboard", "Prices, brands, years and mileage of the cleaned data, with filters and charts.", "aqua", "app_pages/dashboard.py", "See the dashboard"),
    ("📝", "Evaluate the app", "Share your feedback with our evaluation form, on Kobo or Google Forms.", "navy", "app_pages/evaluate.py", "Give feedback"),
]
for col, (icon, title, text, color, page, action) in zip(cols, features):
    with col:
        card(icon, title, text, color)
        st.page_link(page, label=action, icon=":material/arrow_forward:")

section("The two data sources")
for col, (key, src) in zip(st.columns(2), SOURCES.items()):
    with col:
        with st.container(border=True):
            st.markdown(f"#### {src['name']}")
            st.caption(src["description"])
            st.markdown(f"🌐 [{src['website'].replace('https://', '')}]({src['website']})  \n"
                        f"📄 **Pages:** {src['pages_label']}  \n"
                        f"🗃️ **SQL table:** `{src['table']}` · **{count_rows(src['table']):,}** rows".replace(",", " "))
            st.markdown(f"**{len(src['variables'])} variables**")
            chips(src["variables"])

section("How the data is collected")
left, right = st.columns(2)
with left:
    step(1, "Scraping with code (Selenium)", "Chrome is driven by Selenium: each page is opened and each listing card is read.")
    step(2, "Cleaning (pandas)", "Prices and mileage become numbers, years are extracted, brands are harmonised, duplicates are removed.")
    step(3, "Storage (SQLite)", "The cleaned data is saved in a SQL database with one table per website.")
with right:
    step(4, "Scraping without code (Web Scraper)", "The same pages are scraped with the Web Scraper Chrome extension; these files stay raw.")
    step(5, "Dashboard", "The cleaned data from the database feeds the charts and indicators of the dashboard.")
    step(6, "Evaluation", "Users rate the app with a form available on KoboToolbox and on Google Forms.")

footer()
