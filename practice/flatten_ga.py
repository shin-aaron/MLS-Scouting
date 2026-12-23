# Load all four goals_added_*.json files into one DataFrame called ga. It's your salary concat line, with pd.read_json.
# Before flattening, run print(ga["team_id"].apply(type).value_counts()). If any are lists, those are players who changed teams, and we'll need to handle them.
# Apply the pattern above to the data column.
# Print ga.shape, result.shape and result.head(12).

from pathlib import Path
import pandas as pd

RAW = Path("data/raw")

files = sorted(RAW.glob(f"goals_added_*.json"))
ga = pd.concat([pd.read_json(f) for f in files], ignore_index=True)


print(len(files))
print(ga.shape)
print(ga["season"].value_counts())

print(ga["team_id"].apply(type).value_counts())