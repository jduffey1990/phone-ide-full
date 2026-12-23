SELECT
  p.category,
  SUM(i.quantity * i.unit_price_cents) AS revenue_cents,
  ROUND(100.0 * SUM(i.quantity * i.unit_price_cents) / SUM(SUM(i.quantity * i.unit_price_cents)) OVER (), 1) AS pct
FROM order_items i
JOIN orders o ON o.id = i.order_id
JOIN products p ON p.id = i.product_id
WHERE o.status = 'paid'
GROUP BY p.category
ORDER BY revenue_cents DESC;
