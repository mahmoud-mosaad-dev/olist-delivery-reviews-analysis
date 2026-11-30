import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

query = Path("sql/09_seller_late_distribution.sql").read_text(encoding="utf-8")

with sqlite3.connect("data/olist.db") as conn:
    df = pd.read_sql_query(query, conn)

total_late = df["late_orders"].sum()
df = df.sort_values("late_orders", ascending=False).reset_index(drop=True)
top10pct = max(1, int(len(df) * 0.10))
share = 100 * df["late_orders"].head(top10pct).sum() / total_late
print(f"sellers analysed: {len(df)}")
print(f"top 10% of sellers ({top10pct}) account for {share:.1f}% of late orders")

fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(df["late_pct"], bins=20, color="#264653")
ax.axvline(8.11, color="#e76f51", linestyle="--")
ax.text(8.5, ax.get_ylim()[1] * 0.9, "Overall 8.11%", color="#e76f51")
ax.set_xlabel("% of a seller's orders that arrived late")
ax.set_ylabel("Number of sellers")
ax.set_title("Seller lateness (sellers with 50+ orders)")
fig.tight_layout()

Path("images").mkdir(exist_ok=True)
fig.savefig("images/seller_late_distribution.png", dpi=150)
print("saved images/seller_late_distribution.png")