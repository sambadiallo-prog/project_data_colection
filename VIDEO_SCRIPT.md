# Video script (10 minutes: 8 min code + 2 min demo)

Tip: record your screen with OBS Studio or the Windows Game Bar (Win + G), upload to YouTube as **Unlisted**.

## Part 1: Code explanation (0:00 – 8:00)

**0:00 – 0:40 · Introduction**
"Hello, my name is ___. This is my final project for the Data Collection course. I scraped car listings from two
Senegalese websites, Dakar-Auto and Gaaraas, I cleaned the data, stored it in a SQL database and built a
Streamlit app to scrape, download, visualise and evaluate the data."

**0:40 – 3:00 · Scraping with Selenium (notebook, Part 1 Dakar-Auto)**
- Show the setup: "I install Selenium for Colab and I launch Chrome with `gs.Chrome()`."
- Show the test on the first page: "I take all the containers with the class `listings-cards__list-item`.
  For one container, I read the title, the link, the status, the category, the price, the image, the owner, and
  the list of infos: mileage, transmission and fuel. The brand and the model come from the link."
- Show the loop: "The loop goes from page `debut` to page `fin`. Dakar-Auto has 2780 pages, so I scraped it in
  28 parts of 100 pages and saved each part in a CSV file. The `try/except` skips a listing if an element is missing."
- "No BeautifulSoup is used: only Selenium, as asked."

**3:00 – 4:00 · Scraping Gaaraas (Part 2)**
- "On Gaaraas each card is `common-ad-card`. I split the text of the card by line and take each value by its
  position: title, city, price, mileage, transmission. The loop goes from page 1 to page 100."

**4:00 – 5:00 · Cleaning**
- "I always start from the raw data. The price '5 500 000 F CFA' becomes the number 5500000 with a regular
  expression that removes everything that is not a digit. Same for the mileage. The year comes from the title.
  Brands like 'land-rover' become 'Land Rover'. I remove the duplicated listings with the link, and I keep only
  the variables of the project: 11 for Dakar-Auto, 7 for Gaaraas."

**5:00 – 5:40 · SQL database**
- "I create the SQLite database `projet_voitures.db` with one table per website, `dakar_auto_table` and
  `gaaraas_table`, and I check that the number of rows is the same as the DataFrame."

**5:40 – 6:20 · Web Scraper (no code)**
- Show the extension and the sitemap: "The start URL contains the page range `[1-2780]` or `[1-100]`.
  A selector Element takes each card, and Text selectors read each variable. I exported the data in CSV without
  cleaning it: these are the raw files of the app."

**6:20 – 7:30 · The Streamlit app code**
- `app.py`: "the navigation with five pages."
- `src/scrapers.py`: "my scraping code, put in functions so the user can choose the number of pages.
  On Streamlit Cloud, Chromium is installed with `packages.txt`."
- `src/cleaning.py` and `src/database.py`: "the same cleaning, and the functions that read and save the tables."
- `app_pages/dashboard.py`: "the indicators and the Plotly charts, with filters."

**7:30 – 8:00 · Evaluation forms**
- "I built the evaluation form on KoboToolbox with conditional questions, a 0 to 10 constraint and an automatic
  satisfaction level, and on Google Forms with sections. Both are linked in the app."

## Part 2: Demo of the deployed app (8:00 – 10:00)

1. **Home** (15 s): the indicators and the two sources.
2. **Scrape Data** (40 s): choose Dakar-Auto, 2 pages, click *Start scraping*, show the progress, the results and the download.
3. **Download Raw Data** (15 s): download one Web Scraper file.
4. **Dashboard** (40 s): switch Dakar-Auto / Gaaraas, filter a brand, show the Prices and Market composition tabs, the data explorer.
5. **Evaluate the App** (10 s): open the Kobo form and the Google form.
"Thank you for watching."
