SELECT s.player_name, s.position, s.age,
       s.perf_pct AS perf_2026,
       prev.perf_pct AS perf_2025,
       prev.minutes AS minutes_2025
FROM shortlist AS s
LEFT JOIN player_percentiles AS prev
  ON prev.player_id = s.player_id AND prev.season = 2025
ORDER BY perf_2025 DESC;