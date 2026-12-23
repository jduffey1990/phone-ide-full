WITH order_totals AS (
  SELECT o.id, o.customer_id, SUM(i.quantity * i.unit_price_cents) AS total
  FROM orders o
  JOIN order_items i ON i.order_id = o.id
  WHERE o.status = 'paid'
  GROUP BY o.id, o.customer_id
)
SELECT AVG(total) AS avg_order_cents
FROM order_totals;
