"""Settings of the app: change the two form links here after creating the forms."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DB_PATH = DATA_DIR / "projet_voitures.db"          # same database name as in the notebook
RAW_DIR = DATA_DIR / "raw_webscraper"              # CSV files exported by the Web Scraper extension
SITEMAP_DIR = DATA_DIR / "sitemaps"

# ---- Evaluation forms (paste the links here) ----
KOBO_FORM_URL = "https://ee.kobotoolbox.org/x/r3zYk4fd"
GOOGLE_FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSf0HzjLgU-XmtLIoznCuIiOL0hZk2Ucx2-xM3-9cIoBAms55A/viewform"

APP_TITLE = "AutoScope Senegal"
APP_SUBTITLE = "Car listings data collection, cleaning and analysis"

SOURCES = {
    "dakar_auto": {
        "name": "Dakar-Auto",
        "website": "https://dakar-auto.com/senegal/voitures-4",
        "url_pattern": "https://dakar-auto.com/senegal/voitures-4?&page={page}",
        "table": "dakar_auto_table",
        "raw_file": "dakar_auto_raw_webscraper.csv",
        "sitemap": "dakar_auto_sitemap.json",
        "max_pages": 2780,
        "pages_label": "All the pages (page 1 to the last page)",
        "description": "Cars for sale in Senegal: new and used vehicles posted by individuals and dealers.",
        "variables": ["brand", "model", "year", "status", "price", "mileage",
                      "transmission", "fuel", "owner", "url_image", "category"],
    },
    "gaaraas": {
        "name": "Gaaraas",
        "website": "https://www.gaaraas.com/fr/users/dakar-auto",
        "url_pattern": "https://www.gaaraas.com/fr/users/dakar-auto?page={page}",
        "table": "gaaraas_table",
        "raw_file": "gaaraas_raw_webscraper.csv",
        "sitemap": "gaaraas_sitemap.json",
        "max_pages": 100,
        "pages_label": "Pages 1 to 100",
        "description": "Car listings published in Dakar on the Gaaraas marketplace.",
        "variables": ["brand", "model", "year", "price", "mileage", "transmission", "region"],
    },
}
