import sqlite3
from pathlib import Path
import pandas as pd

conn = sqlite3.connect("data/mls.db")

def run_script(path):
    """Run a .sql file that creates a view."""
    conn.executescript(Path(path).read_text())

def show(query):
    """Run one SELECT and print the result."""
    print(pd.read_sql(query, conn).to_string(), "\n")

# views, in dependency order
run_script("sql/01_player_season.sql")
run_script("sql/02_percentiles.sql")
run_script("sql/04_shortlist.sql")

# results
show(Path("sql/03_position_strength.sql").read_text())
show("SELECT * FROM shortlist")
show(Path("sql/05_consistency.sql").read_text())

pairs = pd.read_sql(Path("sql/06_pairs.sql").read_text(), conn)
print(pairs.shape)
print(pairs["season"].value_counts())

conn.close()