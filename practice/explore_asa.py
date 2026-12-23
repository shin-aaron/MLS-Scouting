from itscalledsoccer.client import AmericanSoccerAnalysis
import pandas as pd

asa = AmericanSoccerAnalysis()

salaries = asa.get_player_salaries(leagues="mls", season_name="2026")
salaries = salaries.to_pandas()
print(type(salaries))        # what kind of object is this?
print(salaries.columns)      # works whether it's pandas or Polars
print(salaries.head())

print(salaries.dtypes)
print(salaries["mlspa_release"].unique())
print(salaries["position"].unique())
print(salaries["player_id"].duplicated().sum())

for col in ["base_salary", "guaranteed_compensation"]:
    converted = pd.to_numeric(salaries[col], errors="coerce")
    print(col, "non-numeric:", converted.isna().sum())
    salaries[col] = converted

print(salaries[["base_salary", "guaranteed_compensation"]].describe())

teams = asa.get_teams('mls').to_pandas()
players = asa.get_players(names="Lewandowski").to_pandas()
print(players.columns)
print(players.head())

players1 = asa.get_players(names="Haile-Selassie").to_pandas()
print(players1.columns)
print(players1.head())
print(players1[["player_id", "player_name", "competition"]])

hs_id = players1["player_id"].iloc[0]
print(hs_id in salaries["player_id"].values)

print(teams.columns)
print(teams.head(15))

chi_id = "X0Oq66zq6D"
chi = salaries[salaries["team_id"] == chi_id]
print(len(chi))

players_all = asa.get_players(leagues="mls").to_pandas()
print(players_all.shape)
print(players_all["player_id"].duplicated().sum())
names = players_all[["player_id", "player_name", "primary_general_position"]].drop_duplicates(subset="player_id")

chi = salaries[salaries["team_id"] == chi_id].copy()
before = len(chi)

chi_named = chi.merge(names, on='player_id', how="left")
print(before, len(chi_named))

print(chi_named["player_name"].isna().sum())
print(chi_named["primary_general_position"].value_counts())
ga = asa.get_player_goals_added(leagues="mls", season_name="2026").to_pandas()
xg = asa.get_player_xgoals(leagues="mls", season_name="2026").to_pandas()
