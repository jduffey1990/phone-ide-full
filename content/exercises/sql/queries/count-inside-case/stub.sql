SELECT substr(ordered_at, 1, 7) AS month
FROM orders
GROUP BY month
ORDER BY month;
