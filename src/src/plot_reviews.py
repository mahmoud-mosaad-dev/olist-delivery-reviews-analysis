import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

query = Path("sql/05_late_vs_ontime_reviews.sql").read_text(encoding="utf-8")

with sqlite3.connect("data/olist.db") as conn:
    df = pd.read_sql_query(query, conn)

df = df.set_index("delivery_status").loc[["on_time", "late"]]

fig, ax = plt.subplots(figsize=(6, 4))
bars = ax.bar(["On time", "Late"], df["avg_review_score"],
              color=["#2a9d8f", "#e76f51"])
ax.bar_label(bars, fmt="%.2f")
ax.set_ylim(0, 5)
ax.set_ylabel("Average review score (1-5)")
ax.set_title("Late deliveries get much lower reviews")
fig.tight_layout()

Path("images").mkdir(exist_ok=True)
fig.savefig("images/reviews_late_vs_ontime.png", dpi=150)
print("saved images/reviews_late_vs_ontime.png")