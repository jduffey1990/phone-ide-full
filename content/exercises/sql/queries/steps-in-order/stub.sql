SELECT
  COUNT(DISTINCT CASE WHEN kind = 'view' THEN user_id END) AS viewed
FROM events;
