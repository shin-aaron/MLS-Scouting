# import sqlite3
# from pathlib import Path
# import pandas as pd

# conn = sqlite3.connect("data/mls.db")

# # creates the view (two statements, so executescript)
# conn.executescript(Path("sql/01_player_season.sql").read_text())

# # one SELECT, so read_sql
# pct = pd.read_sql(Path("sql/02_percentiles.sql").read_text(), conn)
# print(pct.shape)

# chi = pct[(pct["team_id"] == "X0Oq66zq6D") & (pct["season"] == 2026)]
# print(chi.sort_values("perf_pct", ascending=False).to_string())

# conn.close()

import sqlite3
from pathlib import Path
import pandas as pd

conn = sqlite3.connect("data/mls.db")

# create the two views, in this order (02 reads from 01)
conn.executescript(Path("sql/01_player_season.sql").read_text())
conn.executescript(Path("sql/02_percentiles.sql").read_text())

positions = pd.read_sql(Path("sql/03_position_strength.sql").read_text(), conn)
print(positions.to_string())

shortlist = pd.read_sql(Path("sql/04_shortlist.sql").read_text(), conn)
print(shortlist.to_string())

conn.close()