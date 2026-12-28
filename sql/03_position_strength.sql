SELECT position,
       COUNT(*) AS players,
       SUM(perf_pct * minutes) / SUM(minutes) AS weighted_perf,
       AVG(perf_pct - pay_pct) AS avg_value_gap
FROM player_percentiles
WHERE team_id = 'X0Oq66zq6D' AND season = 2026
GROUP BY position
ORDER BY weighted_perf;