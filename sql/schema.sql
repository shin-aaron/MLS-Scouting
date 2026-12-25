DROP TABLE IF EXISTS goals_added;
DROP TABLE IF EXISTS player_stats;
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

CREATE TABLE player_stats (
    player_id TEXT REFERENCES players(player_id),
    season INTEGER,
    team_id TEXT REFERENCES teams(team_id),
    general_position TEXT,
    minutes_played INTEGER,
    shots INTEGER,
    goals INTEGER,
    xgoals REAL,
    key_passes INTEGER,
    primary_assists INTEGER,
    xassists REAL,
    PRIMARY KEY (player_id, team_id, season)
);

CREATE TABLE goals_added (
    player_id TEXT,
    season INTEGER,
    team_id TEXT,
    action_type TEXT,
    goals_added_raw REAL,
    goals_added_above_avg REAL,
    count_actions INTEGER,
    PRIMARY KEY (player_id, team_id, season, action_type),
    FOREIGN KEY (player_id, season, team_id)
        REFERENCES player_stats (player_id, season, team_id)
);