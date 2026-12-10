"""
Create the SQLite database of the app from the cleaned CSV files of the notebook.

Usage:  python build_database.py dakar_auto_propre.csv gaaraas_propre.csv
(Or copy directly the file projet_voitures.db created by the notebook into the data folder.)
"""
import sys

import pandas as pd

from src.config import SOURCES
from src.database import save_table

if len(sys.argv) != 3:
    sys.exit(__doc__)

for (key, src), path in zip(SOURCES.items(), sys.argv[1:]):
    df = pd.read_csv(path)
    rows = save_table(df[src["variables"]], src["table"], mode="replace")
    print(f"{src['name']}: {rows} rows saved in the table {src['table']}")
