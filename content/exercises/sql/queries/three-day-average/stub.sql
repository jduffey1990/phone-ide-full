SELECT day, AVG(revenue_cents) OVER (ORDER BY day) AS avg_3d
FROM daily_revenue
ORDER BY day;
