from pathlib import Path
from itscalledsoccer.client import AmericanSoccerAnalysis

asa = AmericanSoccerAnalysis()
asa.request_timeout = 120

RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)   # creates the folder if missing

SEASONS = ["2023", "2024", "2025", "2026"]

for season in SEASONS:
    salaries = asa.get_player_salaries(leagues="mls", season_name=season).to_pandas()
    salaries.to_csv(RAW / f"salaries_{season}.csv", index=False)

    # TODO 1: fetch goals added into `ga`, add a season column, save as JSON
    ga = asa.get_player_goals_added(leagues = 'mls', season_name = season, split_by_teams=True).to_pandas()
    ga['season'] = season
    ga.to_json(RAW / f"goals_added_{season}.json", orient="records")

    # TODO 2: fetch xGoals into `xg`, add a season column, save as CSV
    xg = asa.get_player_xgoals(leagues='mls', season_name = season, split_by_teams=True).to_pandas()
    xg['season'] = season
    xg.to_csv(RAW / f"xg_{season}.csv", index=False)

    print(season, "done:", salaries.shape)

# TODO 3: fetch teams and players, save each once (outside the loop)
teams = asa.get_teams(leagues='mls').to_pandas()
players = asa.get_players(leagues='mls').to_pandas()

teams.to_csv(RAW / f"teams.csv", index=False)
players.to_csv(RAW / f"players.csv", index=False)