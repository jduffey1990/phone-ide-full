SELECT
  substr(ordered_at, 1, 7) AS month,
  COUNT(CASE WHEN status = 'paid' THEN 1 END) AS paid,
  COUNT(CASE WHEN status = 'refunded' THEN 1 END) AS refunded
FROM orders
GROUP BY month
ORDER BY month;
