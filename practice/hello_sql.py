import sqlite3
import pandas as pd

conn = sqlite3.connect("practice.db")   # creates the file if it doesn't exist
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS teams (
    team_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
)
""")
cur.execute("INSERT OR IGNORE INTO teams (name) VALUES (?)", ("Chicago Fire",))
cur.execute("INSERT OR IGNORE INTO teams (name) VALUES (?)", ("Atlanta United",))
cur.execute("INSERT OR IGNORE INTO teams (name) VALUES (?)", ("New York Red Bulls",))


cur.execute("""
CREATE TABLE IF NOT EXISTS matches(
    match_id INTEGER PRIMARY KEY,
    match_date TEXT NOT NULL,
    home_team_id INTEGER NOT NULL,
    away_team_id INTEGER NOT NULL,
    home_goals INTEGER,
    away_goals INTEGER,
    FOREIGN KEY (home_team_id) REFERENCES teams(team_id),
    FOREIGN KEY (away_team_id) REFERENCES teams(team_id),
    UNIQUE (match_date, home_team_id, away_team_id)
)
""")
cur.execute("INSERT OR IGNORE INTO matches (match_date, home_team_id, away_team_id, home_goals, away_goals) VALUES (?,?,?,?,?)", ("2026-10-24", 2, 1, 2, 3))
cur.execute("INSERT OR IGNORE INTO matches (match_date, home_team_id, away_team_id, home_goals, away_goals) VALUES (?,?,?,?,?)", ("2026-11-07", 3, 2, 3, 0))
cur.execute("INSERT OR IGNORE INTO matches (match_date, home_team_id, away_team_id, home_goals, away_goals) VALUES (?,?,?,?,?)", ("2026-11-07", 3, 1, 1, 1))

conn.commit()

# query = (
#     """
#     SELECT match_date, home.name AS home_team, away.name AS away_team, home_goals, away_goals, 
#         CASE WHEN home.name = 'Chicago Fire' THEN home_goals ELSE away_goals END AS fire_goals, 
#         CASE WHEN home.name = 'Chicago Fire' THEN away_goals ELSE home_goals END AS opp_goals
#     FROM matches
#     JOIN teams AS home on home.team_id = matches.home_team_id
#     JOIN teams AS away on away.team_id = matches.away_team_id
#     WHERE home.name = 'Chicago Fire' OR away.name = 'Chicago Fire'
#     ORDER BY match_date DESC
# """
# )

query = (
    """
    SELECT COUNT(match_id) AS matches_played, 
        SUM(CASE WHEN home.name = 'Chicago Fire' THEN home_goals ELSE away_goals END) AS fire_goals, 
        SUM(CASE WHEN home.name = 'Chicago Fire' THEN away_goals ELSE home_goals END) AS opp_goals,
        CASE WHEN home.name = 'Chicago Fire' THEN 'home' ELSE 'away' END AS venue
    FROM matches
    JOIN teams AS home on home.team_id = matches.home_team_id
    JOIN teams AS away on away.team_id = matches.away_team_id
    WHERE home.name = 'Chicago Fire' OR away.name = 'Chicago Fire'
    GROUP BY venue
"""
)

print(pd.read_sql(query, conn))


df = pd.read_sql("SELECT * FROM teams", conn)
print(df)

conn.close()