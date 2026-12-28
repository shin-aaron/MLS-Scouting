SELECT cur.player_id, cur.position, cur.season,
       prev.g_plus_per90 AS prev_g90,
       prev.minutes AS prev_minutes,
       cur.g_plus_per90 AS g90
FROM player_season AS cur
JOIN player_season AS prev
  ON prev.player_id = cur.player_id AND prev.season = cur.season-1
WHERE cur.minutes >= 1080 AND prev.minutes >= 1080;