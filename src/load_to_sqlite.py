import sqlite3
from pathlib import Path
import pandas as pd

raw = Path("data/raw")
db_path = Path("data/olist.db")

with sqlite3.connect(db_path) as conn:
    for f in sorted(raw.glob("*.csv")):
        table = f.stem.replace("olist_", "").replace("_dataset", "")
        pd.read_csv(f).to_sql(table, conn, if_exists="replace", index=False)
        print("loaded", table)