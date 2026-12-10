"""
Selenium scrapers for the two websites.

The extraction code inside the loops is the same as in my notebook
(Projet_Data_Collection.ipynb). For the app, the code is only put inside
functions so that the user can choose the number of pages.
No BeautifulSoup is used: only Selenium.
"""
import os
import shutil

import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


def get_driver():
    """Launch Chrome without a window (headless).

    - On Streamlit Cloud, Chromium and its driver are installed with packages.txt
      (/usr/bin/chromium and /usr/bin/chromedriver).
    - On my computer, Selenium finds Chrome and the driver by itself.
    """
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    driver = _launch(options)
    # wait up to 10 seconds for the listings to appear (the pages are built with JavaScript)
    driver.implicitly_wait(10)
    return driver


def _launch(options):
    chromium = shutil.which("chromium") or shutil.which("chromium-browser")
    chromedriver = shutil.which("chromedriver")
    if chromium and chromedriver and os.path.exists("/usr/bin/chromium"):
        options.binary_location = chromium
        return webdriver.Chrome(service=Service(chromedriver), options=options)
    return webdriver.Chrome(options=options)


def scrape_dakar_auto(driver, nb_pages, start_page=1, on_page=None):
    """Scrape Dakar-Auto from start_page, for nb_pages pages (raw data, not cleaned)."""
    data = []

    for index_page in range(start_page, start_page + nb_pages):
        url = f'https://dakar-auto.com/senegal/voitures-4?&page={index_page}'
        driver.get(url)

        containers = driver.find_elements(By.CLASS_NAME, 'listings-cards__list-item')
        if on_page:
            on_page(index_page, len(containers))

        for container in containers:
          try:
            # title
            title = container.find_element(By.CSS_SELECTOR, 'a.listing-card__aside__inner').get_attribute('title')
            #the link
            link = container.find_element(By.CSS_SELECTOR, 'a.listing-card__aside__inner').get_attribute('href')
            # split the link to get the others
            parts = link.split('/')
            # the brand
            brand = parts[-3]
            # the model
            model = parts[-2]
            # status
            status = container.find_element(By.CSS_SELECTOR, 'small.badge').text
            # category (without the status)
            category = container.find_element(By.CSS_SELECTOR, 'h4.listing-card__header__category').text.replace(status, '').strip()
            #price
            price = container.find_element(By.CSS_SELECTOR, 'h3.listing-card__header__price').text
            #url_image
            url_image = container.find_element(By.TAG_NAME, 'img').get_attribute('src')
            #owner (without 'Par ')
            owner = container.find_element(By.CSS_SELECTOR, 'p.time-author a').text.replace('Par ', '').strip()

            # infos
            infos = container.find_elements(By.CSS_SELECTOR, 'li.listing-card__attribute')
            # mileage
            mileage = infos[1].text
            # transmission
            transmission = infos[2].text
            # fuel
            fuel = infos[3].text

            dic = {
                    'title': title,
                    'brand': brand,
                    'model': model,
                    'status': status,
                    'category': category,
                    'price': price,
                    'url_image': url_image,
                    'owner': owner,
                    'mileage': mileage,
                    'transmission': transmission,
                    'fuel': fuel,
                    'link': link
            }
            data.append(dic)
          except:
           pass

    return pd.DataFrame(data)


def scrape_gaaraas(driver, nb_pages, start_page=1, on_page=None):
    """Scrape Gaaraas from start_page, for nb_pages pages (raw data, not cleaned)."""
    data = []

    for index_page in range(start_page, start_page + nb_pages):
        url = f'https://www.gaaraas.com/fr/users/dakar-auto?page={index_page}'
        driver.get(url)

        containers = driver.find_elements(By.CLASS_NAME, 'common-ad-card')
        if on_page:
            on_page(index_page, len(containers))

        for container in containers:
          try:
            # the text of this listing, split by line
            compos = container.text.split('\n')

            # the link
            link = container.get_attribute('href')
            # title
            title = compos[2]
            # year
            year = title.split(' ')[0]
            #city
            city = compos[3]
            # Price
            price = compos[5].strip('CFA ')
            # mileage
            mileage = compos[7].strip(' KM')
            # Availability
            availability = compos[8]
            # Transmission
            transmission = compos[9]
            # Listing
            listing = compos[10]
            # url_image
            url_image = container.find_element(By.TAG_NAME, 'img').get_attribute('src')

            dic = {
                    'title': title,
                    'year': year,
                    'city': city,
                    'price': price,
                    'mileage': mileage,
                    'availability': availability,
                    'transmission': transmission,
                    'listing': listing,
                    'url_image': url_image,
                    'link': link
            }
            data.append(dic)
          except:
           pass

    return pd.DataFrame(data)
