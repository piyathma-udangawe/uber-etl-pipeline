import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).resolve().parent.parent / "uber_data.db"

def load_to_sqlite(df: pd.DataFrame):
    """Load cleaned Uber data into SQLite database."""

    print(f"📦 Loading data into SQLite DB: {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)

    df.to_sql(
        "uber_trips",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()
    print(" Data successfully loaded into SQLite!")
