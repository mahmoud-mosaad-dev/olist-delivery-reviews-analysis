import sqlite3
import sys
import pandas as pd

sql = open(sys.argv[1], encoding="utf-8").read()

with sqlite3.connect("data/olist.db") as conn:
    result = pd.read_sql_query(sql, conn)

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)
print(result.to_string(index=False))