import math
import sqlite3

import pandas as pd
import streamlit as st

from src import charts
from src.config import DB_PATH, SOURCES
from src.database import read_table
from src.style import fcfa, footer, kpi, number, page_header, section

page_header("📊", "Dashboard",
            "Indicators and charts of the cleaned data collected with Selenium and stored in the SQL database.")


@st.cache_data(ttl=600, show_spinner="Loading the data…")
def load(table):
    df = read_table(table)
    for col in ["year", "price", "mileage"]:
        if col in df:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    # a year equal to 0 on the website means that the year is not given
    df.loc[df["year"] < 1900, "year"] = None
    return df


source_key = st.segmented_control("Data source", list(SOURCES), format_func=lambda k: SOURCES[k]["name"],
                                  default="dakar_auto", label_visibility="collapsed") or "dakar_auto"
src = SOURCES[source_key]
data = load(src["table"])

if data.empty:
    st.warning(f"The table `{src['table']}` is empty. Scrape some pages on the **Scrape Data** page first.")
    st.stop()

# ---------------- filters (one row above the charts) ----------------
with st.container(border=True):
    f1, f2, f3, f4 = st.columns([1.6, 1.2, 1.2, 1])
    brands = data["brand"].value_counts().index.tolist()
    sel_brands = f1.multiselect("Brand", brands, placeholder="All brands")
    years = data["year"].dropna()
    y_min, y_max = int(years.min()), int(years.max())
    sel_years = f2.slider("Year", y_min, y_max, (y_min, y_max)) if y_min < y_max else (y_min, y_max)
    p99 = data["price"].quantile(0.99)
    p_top = max(1, math.ceil(p99 / 1_000_000)) if p99 == p99 else 1
    sel_price = f3.slider("Price (million FCFA)", 0, p_top, (0, p_top),
                          help="The right handle at the maximum also keeps the most expensive cars.")
    transmissions = sorted(data["transmission"].dropna().unique().tolist())
    sel_trans = f4.multiselect("Transmission", transmissions, placeholder="All")

df = data.copy()
if sel_brands:
    df = df[df["brand"].isin(sel_brands)]
if (sel_years[0], sel_years[1]) != (y_min, y_max):
    df = df[df["year"].between(*sel_years)]
low, high = sel_price[0] * 1_000_000, sel_price[1] * 1_000_000
if tuple(sel_price) != (0, p_top):
    keep_expensive = sel_price[1] == p_top          # right handle at the maximum: keep the most expensive cars
    df = df[(df["price"] >= low) & ((df["price"] <= high) | keep_expensive)]
if sel_trans:
    df = df[df["transmission"].isin(sel_trans)]

if df.empty:
    st.info("No listing matches these filters.")
    st.stop()

# ---------------- KPIs ----------------
c = st.columns(5)
with c[0]:
    kpi("Listings", number(len(df)), f"of {number(len(data))} in {src['name']}", accent=True)
with c[1]:
    kpi("Median price", fcfa(df["price"].median()), "half cost less")
with c[2]:
    kpi("Average price", fcfa(df["price"].mean()), "pulled up by luxury cars")
with c[3]:
    kpi("Median mileage", f"{number(df['mileage'].median())} km", "distance driven")
with c[4]:
    kpi("Median year", f'{df["year"].median():.0f}' if df["year"].notna().any() else "–", f"{df['brand'].nunique()} brands")
st.write("")

tab1, tab2, tab3, tab4 = st.tabs([":material/insights: Overview", ":material/payments: Prices",
                                  ":material/pie_chart: Market composition", ":material/table_view: Data explorer"])

with tab1:
    a, b = st.columns(2)
    with a:
        st.plotly_chart(charts.bar_h(df["brand"].value_counts().head(10), "Top 10 brands by number of listings",
                                     "Listings"), width="stretch", config={"displayModeBar": False})
    with b:
        top_models = (df["brand"] + " " + df["model"].fillna("")).str.strip().value_counts().head(10)
        st.plotly_chart(charts.bar_h(top_models, "Top 10 models by number of listings", "Listings"),
                        width="stretch", config={"displayModeBar": False})
    per_year = df.dropna(subset=["year"]).groupby(df["year"].dropna().astype(int)).size()
    per_year = per_year[per_year.index >= 1990]
    st.plotly_chart(charts.bar_v(per_year, "Listings by year of the car (1990 and after)", "Year", "Listings"),
                    width="stretch", config={"displayModeBar": False})

with tab2:
    a, b = st.columns(2)
    with a:
        top = df["brand"].value_counts().head(10).index
        med = df[df["brand"].isin(top)].groupby("brand")["price"].median().dropna()
        st.plotly_chart(charts.bar_h(med / 1_000_000, "Median price of the 10 most listed brands",
                                     "Median price (M FCFA)", fmt=",.1f", suffix=" M"), width="stretch", config={"displayModeBar": False})
    with b:
        prices = df["price"].dropna()
        prices = prices[prices <= prices.quantile(0.99)] / 1_000_000
        st.plotly_chart(charts.histogram(prices, "Distribution of prices", "Price (million FCFA)",
                                         "Top 1% of prices hidden"), width="stretch", config={"displayModeBar": False})
    a, b = st.columns(2)
    with a:
        by_year = df.dropna(subset=["year", "price"])
        by_year = by_year[by_year["year"] >= 1995].groupby(by_year["year"].astype(int))["price"].agg(["median", "size"])
        by_year = by_year[by_year["size"] >= 5]["median"] / 1_000_000   # only the years with at least 5 cars
        st.plotly_chart(charts.line(by_year, "Median price by year of the car (years with 5+ cars)", "Year", "Median price (M FCFA)",
                                    fmt=",.1f"), width="stretch", config={"displayModeBar": False})
    with b:
        st.plotly_chart(charts.scatter(df, "Price and mileage of each car"), width="stretch", config={"displayModeBar": False})

with tab3:
    a, b = st.columns(2)
    with a:
        st.plotly_chart(charts.donut(df["transmission"].value_counts(), "Transmission"), width="stretch", config={"displayModeBar": False})
    with b:
        if source_key == "dakar_auto":
            st.plotly_chart(charts.donut(df["fuel"].value_counts(), "Fuel type"), width="stretch", config={"displayModeBar": False})
        elif df["region"].nunique() > 1:
            st.plotly_chart(charts.bar_h(df["region"].value_counts().head(10), "Listings by region", "Listings"),
                            width="stretch", config={"displayModeBar": False})
        else:
            med_t = df.groupby("transmission")["price"].median().dropna() / 1_000_000
            st.plotly_chart(charts.bar_h(med_t, f"Median price by transmission (all listings in "
                                                f"{df['region'].iloc[0]})", "Median price (M FCFA)",
                                         fmt=",.1f", suffix=" M"), width="stretch", config={"displayModeBar": False})
    if source_key == "dakar_auto":
        a, b = st.columns(2)
        with a:
            st.plotly_chart(charts.bar_h(df["category"].value_counts().head(10), "Vehicle categories", "Listings"),
                            width="stretch", config={"displayModeBar": False})
        with b:
            st.plotly_chart(charts.donut(df["status"].value_counts(), "Condition of the cars (status)"),
                            width="stretch", config={"displayModeBar": False})
        med_cat = df.groupby("category")["price"].median().dropna() / 1_000_000
        st.plotly_chart(charts.bar_h(med_cat, "Median price by vehicle category", "Median price", fmt=",.1f",
                                     suffix=" M"), width="stretch", config={"displayModeBar": False})

with tab4:
    st.caption(f"{number(len(df))} listings match the filters.")
    cfg = {"price": st.column_config.NumberColumn("price (FCFA)", format="localized"),
           "mileage": st.column_config.NumberColumn("mileage (km)", format="localized"),
           "year": st.column_config.NumberColumn("year", format="%d"),
           "url_image": st.column_config.ImageColumn("image", width="small")}
    st.dataframe(df, width="stretch", hide_index=True, column_config=cfg, height=460)
    st.download_button("Download the filtered data (CSV)", df.to_csv(index=False).encode("utf-8"),
                       f"{source_key}_filtered.csv", "text/csv", icon=":material/download:", type="primary")

    section("Query the SQL database")
    st.caption("Read-only access to the SQLite database. Tables: `dakar_auto_table`, `gaaraas_table`.")
    query = st.text_area("SQL query", height=150, key=f"sql_{source_key}",
                         value=f"SELECT brand, COUNT(*) AS listings, ROUND(AVG(price)) AS avg_price\n"
                               f"FROM {src['table']}\nGROUP BY brand\nORDER BY listings DESC\nLIMIT 10;")
    if st.button("Run the query", icon=":material/play_arrow:"):
        if not query.strip().lower().startswith(("select", "with")):
            st.error("Only SELECT queries are allowed here.")
        else:
            try:
                with sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True) as conn:
                    st.dataframe(pd.read_sql_query(query, conn), width="stretch", hide_index=True)
            except Exception as e:
                st.error(f"Query error: {e}")

footer()
