WITH firsts AS (
  SELECT
    user_id,
    MIN(CASE WHEN kind = 'view' THEN at END) AS viewed_at,
    MIN(CASE WHEN kind = 'cart' THEN at END) AS carted_at,
    MIN(CASE WHEN kind = 'purchase' THEN at END) AS purchased_at
  FROM events
  GROUP BY user_id
)
SELECT
  COUNT(viewed_at) AS viewed,
  COUNT(CASE WHEN carted_at >= viewed_at THEN 1 END) AS carted,
  COUNT(CASE WHEN carted_at >= viewed_at AND purchased_at >= carted_at THEN 1 END) AS purchased
FROM firsts;
