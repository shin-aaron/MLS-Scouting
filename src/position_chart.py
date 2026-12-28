import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("data/mls.db")
for f in ["sql/01_player_season.sql", "sql/02_percentiles.sql"]:
    conn.executescript(Path(f).read_text())
pos = pd.read_sql(Path("sql/03_position_strength.sql").read_text(), conn)
conn.close()

labels = pos["position"] + " (" + pos["players"].astype(str) + ")"
plt.barh(labels, pos["weighted_perf"] * 100)
plt.gca().invert_yaxis()                      # weakest on top
plt.axvline(50, color="gray", linestyle="--") # league midpoint
plt.xlabel("g+ per 90 percentile vs. MLS peers (minutes-weighted)")
plt.title("Chicago Fire 2026 by position (number of players)")
plt.savefig("report/position_strength.png", dpi=200, bbox_inches="tight")