SELECT
  day,
  AVG(revenue_cents) OVER (ORDER BY day ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS avg_3d
FROM daily_revenue
ORDER BY day;
