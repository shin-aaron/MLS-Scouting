import sqlite3
from pathlib import Path
import pandas as pd

conn = sqlite3.connect("data/mls.db")
query = Path("sql/01_player_season.sql").read_text()   # reads your .sql file
df = pd.read_sql(query, conn)

print(df.shape)
print(df.duplicated(["player_id", "season"]).sum())
print(df.sort_values("guaranteed_compensation", ascending=False).head(10).to_string())

conn.close()