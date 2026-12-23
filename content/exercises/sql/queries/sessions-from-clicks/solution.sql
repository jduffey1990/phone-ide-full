WITH flagged AS (
  SELECT
    user_id,
    at,
    CASE
      WHEN unixepoch(at) - unixepoch(LAG(at) OVER (PARTITION BY user_id ORDER BY at)) <= 1800 THEN 0
      ELSE 1
    END AS starts_session
  FROM events
),
numbered AS (
  SELECT
    user_id,
    at,
    SUM(starts_session) OVER (PARTITION BY user_id ORDER BY at ROWS UNBOUNDED PRECEDING) AS session
  FROM flagged
)
SELECT user_id, session, MIN(at) AS started_at, COUNT(*) AS events
FROM numbered
GROUP BY user_id, session
ORDER BY user_id, session;
