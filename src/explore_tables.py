import pandas as pd
from pathlib import Path

raw = Path("data/raw")

for f in sorted(raw.glob("*.csv")):
    df = pd.read_csv(f)
    print("=" * 60)
    print(f.name, "| rows:", len(df), "| columns:", len(df.columns))
    print(list(df.columns))