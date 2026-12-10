"""
Cleaning of the raw Selenium data.
Same steps as in my notebook (Projet_Data_Collection.ipynb).
"""
import pandas as pd

DAKAR_COLUMNS = ['brand', 'model', 'year', 'status', 'price', 'mileage',
                 'transmission', 'fuel', 'owner', 'url_image', 'category']
GAARAAS_COLUMNS = ['brand', 'model', 'year', 'price', 'mileage', 'transmission', 'region']


def clean_dakar_auto(df_1):
    # always start again from the raw data
    df_clean = df_1.copy()
    if df_clean.empty:
        return pd.DataFrame(columns=DAKAR_COLUMNS)

    # Price : 5 500 000 F CFA to 5500000
    df_clean['price'] = (df_clean['price'].astype(str).str.replace(r'\D', '', regex=True))
    df_clean['price'] = pd.to_numeric(df_clean['price'], errors='coerce')

    # mileage : "180000 km" to  180000
    df_clean['mileage'] = (df_clean['mileage'].astype(str).str.replace(r'\D', '', regex=True))
    df_clean['mileage'] = pd.to_numeric(df_clean['mileage'], errors='coerce')

    # year : the last word of the title ('Hyundai Tuckson 2013')
    df_clean['year'] = pd.to_numeric(df_clean['title'].str.split(' ').str[-1], errors='coerce')
    # a year equal to 0 on the website means that the year is not given
    df_clean.loc[df_clean['year'] < 1900, 'year'] = None

    # brand and model : 'land-rover' to 'Land Rover'
    df_clean['brand'] = df_clean['brand'].str.replace('-', ' ').str.title()
    df_clean['model'] = df_clean['model'].str.replace('-', ' ').str.title()

    # remove the duplicated listings (same link)
    df_clean = df_clean.drop_duplicates(subset='link')

    # the 11 variables of the project
    df_clean = df_clean[DAKAR_COLUMNS]
    return df_clean.reset_index(drop=True)


def clean_gaaraas(df_2):
    # always start again from the raw data
    df_clean = df_2.copy()
    if df_clean.empty:
        return pd.DataFrame(columns=GAARAAS_COLUMNS)

    # Price : 5 500 000  to 5500000
    df_clean['price'] = (df_clean['price'].astype(str).str.replace(r'\D', '', regex=True))
    df_clean['price'] = pd.to_numeric(df_clean['price'], errors='coerce')

    # mileage : "180000 " to  180000
    df_clean['mileage'] = (df_clean['mileage'].astype(str).str.replace(r'\D', '', regex=True))
    df_clean['mileage'] = pd.to_numeric(df_clean['mileage'], errors='coerce')

    # year : text to number
    df_clean['year'] = pd.to_numeric(df_clean['year'], errors='coerce')

    # the name without the year : '2008 Renault Scenic' to 'Renault Scenic'
    df_clean['name'] = df_clean['title'].str.split(' ').str[1:].str.join(' ')

    # brand and model : the first word is the brand, the others are the model
    df_clean['brand'] = df_clean['name'].str.split(' ').str[0]
    df_clean['model'] = df_clean['name'].str.split(' ').str[1:].str.join(' ')

    # brands written with two words : 'Land Rover Range Rover'
    for two_words in ['Land Rover', 'Alfa Romeo', 'Aston Martin', 'Rolls Royce', 'Great Wall']:
        starts = df_clean['name'].str.startswith(two_words)
        df_clean.loc[starts, 'brand'] = two_words
        df_clean.loc[starts, 'model'] = df_clean.loc[starts, 'name'].str[len(two_words):].str.strip()

    # region = the city
    df_clean = df_clean.rename(columns={'city': 'region'})

    # remove the duplicated listings (same link)
    df_clean = df_clean.drop_duplicates(subset='link')

    # the 7 variables of the project
    df_clean = df_clean[GAARAAS_COLUMNS]
    return df_clean.reset_index(drop=True)
