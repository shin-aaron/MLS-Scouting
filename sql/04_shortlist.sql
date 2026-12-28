DROP VIEW IF EXISTS shortlist;
CREATE VIEW shortlist AS

SELECT pp.player_id, pp.player_name, t.team_name, pp.position, pp.minutes,
       2026 - CAST(SUBSTR(p.birth_date, 1, 4) AS INTEGER) AS age,
       pp.guaranteed_compensation, pp.perf_pct, pp.pay_pct,
       pp.perf_pct - pp.pay_pct AS value_gap
FROM player_percentiles AS pp
JOIN players AS p ON p.player_id = pp.player_id
JOIN teams AS t ON t.team_id = pp.team_id
WHERE pp.season = 2026
  AND pp.team_id != 'X0Oq66zq6D'
  AND pp.position IN ('DM', 'FB') -- Defensive Midfielders and Fullbacks
  AND pp.perf_pct >= 0.8 -- g+ per 90 ranks at or above 80% of players in the same position
  AND pp.pay_pct <= 0.4 -- pay ranks no higher than 40% of players in the same position
ORDER BY value_gap DESC
LIMIT 10;