"""SQLite database of the app: one table per source (same tables as in the notebook)."""
import sqlite3

import pandas as pd

from src.config import DB_PATH


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def table_exists(table):
    with get_connection() as conn:
        res = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()
    return res is not None


def read_table(table):
    """Read a whole table (empty DataFrame if the table does not exist yet)."""
    if not table_exists(table):
        return pd.DataFrame()
    with get_connection() as conn:
        return pd.read_sql_query(f'SELECT * FROM "{table}"', conn)


def count_rows(table):
    if not table_exists(table):
        return 0
    with get_connection() as conn:
        return conn.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]


def _row_keys(df):
    """One text per row, to compare rows (numbers written the same way, empty values as '')."""
    def norm(v):
        if v is None or (isinstance(v, float) and v != v):
            return ""
        if isinstance(v, (int, float)):
            return repr(float(v))
        return str(v)
    return df.apply(lambda row: "|".join(norm(v) for v in row), axis=1)


def save_table(df, table, mode="append"):
    """Save cleaned data in the database.

    mode = "append"  : add only the rows that are not already in the table
    mode = "replace" : delete the table and create it again with df (like in the notebook)
    Returns the number of rows in the table after saving.
    """
    with get_connection() as conn:
        if mode == "replace" or not table_exists(table):
            conn.execute(f'DROP TABLE IF EXISTS "{table}"')
            conn.commit()
            df.to_sql(table, conn, index=False)
        else:
            # keep only the new rows that are not already in the table, then add them
            old = pd.read_sql_query(f'SELECT * FROM "{table}"', conn)
            new = df[old.columns]
            new = new[~_row_keys(new).isin(set(_row_keys(old)))].drop_duplicates()
            if not new.empty:
                new.to_sql(table, conn, index=False, if_exists="append")
        conn.commit()
        return conn.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
