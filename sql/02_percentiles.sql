DROP VIEW IF EXISTS player_percentiles;
CREATE VIEW player_percentiles AS

SELECT player_id, player_name, team_id, season, position, minutes,
       guaranteed_compensation, g_plus_per90,
       PERCENT_RANK() OVER (
           PARTITION BY season, position ORDER BY g_plus_per90) AS perf_pct,
       PERCENT_RANK() OVER (
           PARTITION BY season, position ORDER BY guaranteed_compensation) AS pay_pct
FROM player_season
WHERE position IS NOT NULL
  AND minutes >= 1080; --12 full games out of 34 league games seems reasonable.