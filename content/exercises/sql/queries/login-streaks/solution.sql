WITH login_days AS (
  SELECT DISTINCT user_id, date(at) AS day
  FROM events
  WHERE kind = 'login'
),
labeled AS (
  SELECT
    user_id,
    day,
    julianday(day) - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY day) AS island
  FROM login_days
)
SELECT user_id, MIN(day) AS streak_start, MAX(day) AS streak_end, COUNT(*) AS days
FROM labeled
GROUP BY user_id, island
ORDER BY user_id, streak_start;
