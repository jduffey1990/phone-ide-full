WITH active_months AS (
  SELECT DISTINCT user_id, strftime('%Y-%m', at) AS month
  FROM events
)
SELECT
  strftime('%Y-%m', u.signed_up_on) AS cohort,
  COUNT(*) AS users,
  COUNT(a.user_id) AS retained
FROM users u
LEFT JOIN active_months a
  ON a.user_id = u.id
  AND a.month = strftime('%Y-%m', u.signed_up_on, 'start of month', '+1 month')
GROUP BY cohort
ORDER BY cohort;
