import pandas as pd
import streamlit as st

from src.config import RAW_DIR, SITEMAP_DIR, SOURCES
from src.style import footer, kpi, number, page_header, section

page_header("⬇️", "Download Raw Data",
            "Raw data collected without code with the Web Scraper Chrome extension. "
            "These files are exactly as exported: they are not cleaned.")


@st.cache_data(show_spinner=False)
def load_raw(path, modified):
    return pd.read_csv(path)


for key, src in SOURCES.items():
    path = RAW_DIR / src["raw_file"]
    sitemap = SITEMAP_DIR / src["sitemap"]
    section(src["name"])
    with st.container(border=True):
        if not path.exists():
            st.warning(f"The raw file of {src['name']} is not available yet. "
                       f"Add the CSV exported by Web Scraper as `data/raw_webscraper/{src['raw_file']}`.",
                       icon=":material/hourglass_empty:")
            continue
        df = load_raw(path, path.stat().st_mtime)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            kpi("Rows", number(len(df)), "raw listings", accent=True)
        with c2:
            kpi("Columns", number(df.shape[1]), "as exported")
        with c3:
            kpi("File size", f"{path.stat().st_size / 1024:,.0f} KB".replace(",", " "), "CSV")
        with c4:
            kpi("Pages", src["pages_label"].split("(")[0].strip(), "scraped with Web Scraper")
        st.write("")
        b1, b2, _ = st.columns([1.2, 1.2, 1.6])
        b1.download_button(f"Download {src['name']} raw data", path.read_bytes(), src["raw_file"], "text/csv",
                           type="primary", icon=":material/download:", width="stretch", key=f"dl_{key}")
        if sitemap.exists():
            b2.download_button("Download the Web Scraper sitemap", sitemap.read_bytes(), src["sitemap"],
                               "application/json", icon=":material/account_tree:", width="stretch",
                               key=f"sm_{key}")
        with st.expander("Preview of the first 50 rows"):
            st.dataframe(df.head(50), width="stretch", hide_index=True)

with st.expander("How was this data collected?", icon=":material/help:"):
    st.markdown("""
1. Install the **Web Scraper** extension in Chrome and open the developer tools (F12) → *Web Scraper*.
2. Import the sitemap (JSON) of the website: the start URL contains the page range, for example
   `https://www.gaaraas.com/fr/users/dakar-auto?page=[1-100]`.
3. A selector *Element* selects each listing card, and *Text* / *Image* selectors read each variable inside the card.
4. Click **Scrape**, then **Export data → CSV**. The file is used **as it is**, without any cleaning.
""")

footer()
