import sqlite3
from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
conn = sqlite3.connect("data/mls.db")
conn.executescript(Path("sql/schema.sql").read_text())   # runs your schema

teams = pd.read_csv(RAW / "teams.csv")
teams[["team_id", "team_name", "team_abbreviation"]].to_sql(
    "teams", conn, if_exists="append", index=False)

players = pd.read_csv(RAW / "players.csv")
players[["player_id", "player_name", "primary_general_position", "birth_date"]].to_sql(
    "players", conn, if_exists="append", index=False)

files = sorted(RAW.glob("salaries_*.csv"))
salaries = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
print(salaries.groupby("season_name")["mlspa_release"].unique())
print(salaries.duplicated(["player_id", "season_name"]).sum())

salaries = salaries.sort_values("mlspa_release")        # oldest first
salaries = salaries.drop_duplicates(subset=["player_id", "season_name"], keep="last")
salaries.to_sql("salaries", conn, if_exists="append", index=False)

for table in ["teams", "players", "salaries"]:
    print(table, conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0])

print(pd.read_sql("PRAGMA foreign_key_check", conn))

conn.commit()
conn.close()