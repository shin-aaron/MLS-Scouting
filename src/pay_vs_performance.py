import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("data/mls.db")
conn.executescript(Path("sql/01_player_season.sql").read_text())
conn.executescript(Path("sql/02_percentiles.sql").read_text())
pct = pd.read_sql("SELECT * FROM player_percentiles", conn)
conn.close()

# how closely do pay rank and performance rank move together?
for season, group in pct.groupby("season"):
    r = group["pay_pct"].corr(group["perf_pct"])
    print(season, "r =", round(r, 3), "R² =", round(r**2, 3), "n =", len(group))

# chart for 2026, with Chicago highlighted
data = pct[pct["season"] == 2026]
chi = data[data["team_id"] == "X0Oq66zq6D"]
plt.scatter(data["pay_pct"], data["perf_pct"], alpha=0.3, label="MLS")
plt.scatter(chi["pay_pct"], chi["perf_pct"], color="red", label="Chicago Fire")
plt.xlabel("Pay rank within position (0 = lowest, 1 = highest)")
plt.ylabel("g+ per 90 rank within position (0 = worst, 1 = best)")
plt.title("Pay vs. performance, MLS 2026")
plt.legend(loc="upper left", bbox_to_anchor=(1.02, 1))
for _, row in chi.iterrows():
    plt.annotate(row["player_name"].split()[-1],      # last name
                 (row["pay_pct"], row["perf_pct"]),
                 fontsize=7, xytext=(4, 4), textcoords="offset points")
plt.savefig("report/pay_vs_performance.png", dpi=150, bbox_inches="tight")