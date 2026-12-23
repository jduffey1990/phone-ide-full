WITH spend AS (
  SELECT o.customer_id, SUM(i.quantity * i.unit_price_cents) AS spent_cents
  FROM orders o
  JOIN order_items i ON i.order_id = o.id
  WHERE o.status = 'paid'
  GROUP BY o.customer_id
)
SELECT c.name, s.spent_cents
FROM spend s
JOIN customers c ON c.id = s.customer_id
WHERE s.spent_cents > (SELECT AVG(spent_cents) FROM spend)
ORDER BY c.name;
