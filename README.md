# 🚗 AutoScope Senegal: Car Listings Data Collection App

Final exam project of the **Data Collection** course.
The app collects car listings from two Senegalese websites, cleans them, stores them in a SQL database,
lets users download the raw data, explore a dashboard and evaluate the app.

**Live app:** _paste the Streamlit Cloud link here_ · **Video:** _paste the video link here_

**Evaluation forms:** [KoboToolbox](https://ee.kobotoolbox.org/x/r3zYk4fd) · [Google Forms](https://docs.google.com/forms/d/e/1FAIpQLSf0HzjLgU-XmtLIoznCuIiOL0hZk2Ucx2-xM3-9cIoBAms55A/viewform)

## Features

| Page | What it does |
|---|---|
| **Home** | Overview of the project, the two data sources and the data pipeline |
| **Scrape Data** | Choose a website and a number of pages: the listings are scraped live with **Selenium**, cleaned and saved in the database |
| **Download Raw Data** | Download the **raw** (not cleaned) data collected with the **Web Scraper** Chrome extension, and the sitemaps used |
| **Dashboard** | Indicators and interactive charts of the **cleaned** Selenium data (brands, prices, years, mileage, transmission, fuel, categories…), filters, data explorer and read-only SQL queries |
| **Evaluate the App** | Links to the evaluation form on **KoboToolbox** and **Google Forms** |

## Data sources

| Source | Pages | Variables |
|---|---|---|
| [Dakar-Auto](https://dakar-auto.com/senegal/voitures-4) | 1 to the last page (2780) | brand, model, year, status, price, mileage, transmission, fuel, owner, url_image, category |
| [Gaaraas](https://www.gaaraas.com/fr/users/dakar-auto) | 1 to 100 | brand, model, year, price, mileage, transmission, region |

## Project structure

```
├── app.py                     # entry point (navigation + sidebar)
├── app_pages/                 # the 5 pages of the app
├── src/
│   ├── scrapers.py            # Selenium scrapers (no BeautifulSoup)
│   ├── cleaning.py            # cleaning with pandas
│   ├── database.py            # SQLite database (one table per source)
│   ├── charts.py              # Plotly charts of the dashboard
│   ├── style.py               # design (CSS, components)
│   └── config.py              # settings: sources, form links
├── data/
│   ├── projet_voitures.db     # SQLite database: dakar_auto_table, gaaraas_table
│   ├── raw_webscraper/        # raw CSV files exported by Web Scraper
│   └── sitemaps/              # Web Scraper sitemaps (JSON)
├── notebook/                  # scraping + cleaning notebook
├── forms/                     # evaluation form (Kobo XLSForm + Google Forms script)
├── build_database.py          # rebuild the database from the cleaned CSV files
├── requirements.txt           # Python packages
└── packages.txt               # Chromium + driver for Streamlit Cloud
```

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```
Google Chrome must be installed for the live scraping.

## Tools

Python · Selenium · Web Scraper (Chrome extension) · pandas · SQLite · Plotly · Streamlit · KoboToolbox · Google Forms
