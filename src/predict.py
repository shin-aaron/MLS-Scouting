import sqlite3
from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

conn = sqlite3.connect("data/mls.db")
conn.executescript(Path("sql/01_player_season.sql").read_text())
pairs = pd.read_sql(Path("sql/06_pairs.sql").read_text(), conn)
conn.close()

pairs = pairs.dropna(subset=["position"])
train = pairs[pairs["season"] < 2026]
test = pairs[pairs["season"] == 2026]

# baseline 1: everyone gets their position's average (from training data only)
pos_mean = train.groupby("position")["g90"].mean()
base_position = test["position"].map(pos_mean)

# baseline 2: same as last season
base_last = test["prev_g90"]

# model: last season's g+, minutes and position
X = pd.get_dummies(pairs[["prev_g90", "prev_minutes", "position"]],
                   columns=["position"], dtype=float)
model = LinearRegression().fit(X.loc[train.index], train["g90"])
predicted = model.predict(X.loc[test.index])

for name, guess in [("position average", base_position),
                    ("last season", base_last),
                    ("linear regression", predicted)]:
    print(name, round(mean_absolute_error(test["g90"], guess), 4))