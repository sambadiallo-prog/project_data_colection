# Deployment on Streamlit Community Cloud

1. Push this folder to a **public GitHub repository** (`app.py` must be at the root).
2. Go to <https://share.streamlit.io>, sign in with GitHub, click **Create app → Deploy a public app from GitHub**.
3. Choose the repository, the branch `main` and the main file `app.py`, then click **Deploy**.
4. Streamlit Cloud installs:
   - the Python packages of `requirements.txt` (Streamlit, pandas, Plotly, Selenium);
   - the system packages of `packages.txt` (**Chromium** and **chromium-driver**), used by Selenium on the server.
5. After a few minutes the app is online. Copy its link into the README and the submission form.

## Before deploying

- Paste the two form links in `src/config.py` (`KOBO_FORM_URL`, `GOOGLE_FORM_URL`).
- Put the two Web Scraper CSV files in `data/raw_webscraper/`.
- Put the database `projet_voitures.db` (created by the notebook) in `data/`, or rebuild it with
  `python build_database.py dakar_auto_propre.csv gaaraas_propre.csv`.

## Live scraping online

The free Streamlit Cloud server has little memory. Scraping works best with a small number of pages
(1 to 10). For the full websites, the notebook is used and its results are stored in the database.
