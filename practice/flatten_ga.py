from pathlib import Path
import pandas as pd

RAW = Path("data/raw")

files = sorted(RAW.glob(f"goals_added_*.json"))
ga = pd.concat([pd.read_json(f) for f in files], ignore_index=True)

print(len(files))
print(ga.shape)
print(ga["season"].value_counts())
print(ga["team_id"].apply(type).value_counts())

long = ga.explode("data").reset_index(drop=True)
details = pd.json_normalize(long["data"].tolist())
result = pd.concat([long.drop(columns="data"), details], axis=1)

print(ga.shape)
print(result.shape)
print(result.head(12))

xg = pd.concat([pd.read_csv(f) for f in sorted(RAW.glob("xg_*.csv"))], ignore_index=True)
print(xg.columns.tolist())
print(xg.shape)

key = ["player_id", "season", "team_id"]
print("ga repeats:", ga.duplicated(key).sum())
print("xg repeats:", xg.duplicated(key).sum())