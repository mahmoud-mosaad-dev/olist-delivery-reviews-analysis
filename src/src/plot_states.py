import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

query = Path("sql/06_late_by_state.sql").read_text(encoding="utf-8")

with sqlite3.connect("data/olist.db") as conn:
    df = pd.read_sql_query(query, conn)

df = df.sort_values("late_pct")

fig, ax = plt.subplots(figsize=(7, 7))
ax.barh(df["state"], df["late_pct"], color="#e76f51")
ax.axvline(8.11, color="gray", linestyle="--")
ax.text(8.3, 0.2, "Overall 8.11%", color="gray")
ax.set_xlabel("% of delivered orders that arrived late")
ax.set_title("Late deliveries by customer state")
fig.tight_layout()

Path("images").mkdir(exist_ok=True)
fig.savefig("images/late_by_state.png", dpi=150)
print("saved images/late_by_state.png")