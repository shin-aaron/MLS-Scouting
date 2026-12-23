DROP TABLE IF EXISTS salaries;
DROP TABLE IF EXISTS players;
DROP TABLE IF EXISTS teams;

CREATE TABLE teams (
    team_id TEXT PRIMARY KEY,
    team_name TEXT NOT NULL,
    team_abbreviation TEXT
);

CREATE TABLE players(
    player_id TEXT PRIMARY KEY, 
    player_name TEXT,
    primary_general_position TEXT,
    birth_date TEXT
);

CREATE TABLE salaries(
    player_id TEXT REFERENCES players(player_id),
    season_name INTEGER,
    team_id TEXT REFERENCES teams(team_id),
    position TEXT,
    base_salary REAL,
    guaranteed_compensation REAL,
    mlspa_release TEXT,
    PRIMARY KEY (player_id, season_name)
);