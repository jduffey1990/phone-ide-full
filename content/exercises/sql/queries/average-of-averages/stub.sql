WITH order_totals AS (
  SELECT o.id, o.customer_id, SUM(i.quantity * i.unit_price_cents) AS total
  FROM orders o
  JOIN order_items i ON i.order_id = o.id
  WHERE o.status = 'paid'
  GROUP BY o.id, o.customer_id
),
per_customer AS (
  SELECT customer_id, AVG(total) AS avg_total
  FROM order_totals
  GROUP BY customer_id
)
SELECT AVG(avg_total) AS avg_order_cents
FROM per_customer;
