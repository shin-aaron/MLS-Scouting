SELECT pp.player_name, t.team_name, pp.position, pp.minutes,
       2026 - CAST(SUBSTR(p.birth_date, 1, 4) AS INTEGER) AS age,
       pp.guaranteed_compensation, pp.perf_pct, pp.pay_pct,
       pp.perf_pct - pp.pay_pct AS value_gap
FROM player_percentiles AS pp
JOIN players AS p ON p.player_id = pp.player_id
JOIN teams AS t ON t.team_id = pp.team_id
WHERE pp.season = 2026
  AND pp.team_id != 'X0Oq66zq6D'
  AND pp.position IN ('DM', 'FB') -- Defensive Midfielders and Fullbacks
  AND pp.perf_pct >= 0.8 -- performance greater than 80% means clearly good
  AND pp.pay_pct <= 0.4 -- salary less than 60% means affordable
ORDER BY value_gap DESC
LIMIT 10;