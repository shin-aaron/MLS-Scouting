DROP VIEW IF EXISTS player_season;
CREATE VIEW player_season AS

WITH minutes AS (
    SELECT player_id, season, SUM(minutes_played) AS minutes
    FROM player_stats
    GROUP BY player_id, season
), 
ga AS (
    SELECT player_id, season, SUM(goals_added_raw) AS g_plus
    FROM goals_added
    GROUP BY player_id, season
)
SELECT p.player_name,
       s.player_id,
       s.season_name AS season,
       s.team_id,
       s.guaranteed_compensation,
       m.minutes,
       g.g_plus,
       g.g_plus * 90.0 / m.minutes AS g_plus_per90,
       p.primary_general_position AS position
FROM salaries AS s
JOIN players AS p ON p.player_id = s.player_id
JOIN minutes AS m ON m.player_id = s.player_id AND m.season = s.season_name
JOIN ga AS g ON g.player_id = s.player_id AND g.season = s.season_name;