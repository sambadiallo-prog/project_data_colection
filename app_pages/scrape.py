import time

import streamlit as st

from src import scrapers
from src.cleaning import clean_dakar_auto, clean_gaaraas
from src.config import SOURCES
from src.database import count_rows, save_table
from src.style import footer, kpi, number, page_header, section

page_header("🔎", "Scrape Data",
            "Collect car listings live from the websites with Selenium, clean them and save them in the SQL database.")

SCRAPERS = {"dakar_auto": (scrapers.scrape_dakar_auto, clean_dakar_auto),
            "gaaraas": (scrapers.scrape_gaaraas, clean_gaaraas)}

if "scrape_results" not in st.session_state:
    st.session_state.scrape_results = {}

# ---------------- settings ----------------
with st.container(border=True):
    source_key = st.radio("Website to scrape", list(SOURCES), horizontal=True,
                          format_func=lambda k: SOURCES[k]["name"])
    src = SOURCES[source_key]
    st.caption(f"{src['description']}  ·  Available: {src['pages_label'].lower()}  ·  "
               f"{len(src['variables'])} variables")

    c1, c2, c3 = st.columns([1, 1, 1.3])
    nb_pages = c1.number_input("Number of pages to scrape", min_value=1, max_value=src["max_pages"], value=3,
                               help="Each page has about 20 listings. A page takes a few seconds.")
    start_page = c2.number_input("Start at page", min_value=1, max_value=src["max_pages"], value=1)
    with c3:
        st.write("")
        save_db = st.toggle("Save the cleaned data in the database", value=True,
                            help=f"The new listings are added to the table {src['table']} (duplicates are removed).")
    last_page = min(start_page + nb_pages - 1, src["max_pages"])
    nb_pages = last_page - start_page + 1
    st.info(f"Pages **{start_page}** to **{last_page}** of {src['name']} · about **{nb_pages * 20}** listings · "
            f"estimated time: **{max(1, round(nb_pages * 4 / 60))} min**", icon=":material/schedule:")
    start = st.button("Start scraping", type="primary", icon=":material/play_arrow:", width="stretch")

# ---------------- scraping ----------------
if start:
    scrape, clean = SCRAPERS[source_key]
    progress = st.progress(0.0, text="Launching Chrome…")
    with st.status(f"Scraping {src['name']}…", expanded=True) as status:
        t0 = time.time()
        try:
            driver = scrapers.get_driver()
        except Exception as e:
            status.update(label="Chrome could not be started", state="error")
            st.error("The browser could not be launched on this server. Try again in a moment, or run the app "
                     f"locally. Details: {type(e).__name__}")
            st.stop()

        done = {"n": 0}

        def on_page(page, n_listings):
            done["n"] += 1
            progress.progress(done["n"] / nb_pages, text=f"Page {page} · {done['n']}/{nb_pages}")
            st.write(f"✅ Page {page}: {n_listings} listings found")

        try:
            raw = scrape(driver, nb_pages, start_page=start_page, on_page=on_page)
        except Exception as e:
            status.update(label="Scraping stopped because of an error", state="error")
            st.error(f"The scraping stopped: {type(e).__name__}. The website may be slow or unavailable.")
            st.stop()
        finally:
            driver.quit()

        cleaned = clean(raw)
        rows_after = save_table(cleaned, src["table"], mode="append") if save_db and not cleaned.empty else None
        if save_db:
            st.cache_data.clear()
        status.update(label=f"Done: {len(cleaned)} clean listings from {nb_pages} pages in {time.time() - t0:.0f} s",
                      state="complete", expanded=False)
    progress.empty()
    st.session_state.scrape_results[source_key] = {
        "raw": raw, "clean": cleaned, "pages": (start_page, last_page),
        "seconds": time.time() - t0, "rows_after": rows_after}

# ---------------- results ----------------
result = st.session_state.scrape_results.get(source_key)
if result:
    raw, cleaned = result["raw"], result["clean"]
    section(f"Results · {src['name']} · pages {result['pages'][0]} to {result['pages'][1]}")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kpi("Raw listings", number(len(raw)), "read on the pages", accent=True)
    with c2:
        kpi("Clean listings", number(len(cleaned)), "after removing duplicates")
    with c3:
        kpi("Duration", f"{result['seconds']:.0f} s", f"{result['pages'][1] - result['pages'][0] + 1} pages")
    with c4:
        if result["rows_after"] is not None:
            kpi("Rows in the database", number(result["rows_after"]), f"table {src['table']}")
        else:
            kpi("Rows in the database", number(count_rows(src["table"])), "not saved this time")

    if cleaned.empty:
        st.warning("No listing was found on these pages. Gaaraas has listings only on its first pages; "
                   "try pages 1 to 5.")
    else:
        tab_clean, tab_raw = st.tabs(["Cleaned data", "Raw data (Selenium)"])
        col_cfg = {
            "price": st.column_config.NumberColumn("price (FCFA)", format="localized"),
            "mileage": st.column_config.NumberColumn("mileage (km)", format="localized"),
            "year": st.column_config.NumberColumn("year", format="%d"),
            "url_image": st.column_config.ImageColumn("image"),
        }
        with tab_clean:
            st.dataframe(cleaned, width="stretch", hide_index=True, column_config=col_cfg, height=420)
            st.download_button("Download the cleaned data (CSV)", cleaned.to_csv(index=False).encode("utf-8"),
                               f"{source_key}_clean_pages_{result['pages'][0]}_{result['pages'][1]}.csv",
                               "text/csv", icon=":material/download:", type="primary")
        with tab_raw:
            st.dataframe(raw, width="stretch", hide_index=True, height=420)
            st.download_button("Download the raw Selenium data (CSV)", raw.to_csv(index=False).encode("utf-8"),
                               f"{source_key}_raw_selenium_pages_{result['pages'][0]}_{result['pages'][1]}.csv",
                               "text/csv", icon=":material/download:")
else:
    st.markdown("")
    st.caption("Choose a website and a number of pages, then click **Start scraping**. "
               "The listings appear here page by page.")

footer()
