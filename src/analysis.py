import sqlite3
from pathlib import Path
import pandas as pd

conn = sqlite3.connect("data/mls.db")

# creates the view (two statements, so executescript)
conn.executescript(Path("sql/01_player_season.sql").read_text())

# one SELECT, so read_sql
pct = pd.read_sql(Path("sql/02_percentiles.sql").read_text(), conn)
print(pct.shape)

chi = pct[(pct["team_id"] == "X0Oq66zq6D") & (pct["season"] == 2026)]
print(chi.sort_values("perf_pct", ascending=False).to_string())

conn.close()