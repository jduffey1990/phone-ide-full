WITH per_order AS (
  SELECT order_id, SUM(quantity) AS items
  FROM order_items
  GROUP BY order_id
)
SELECT c.name, SUM(p.items) AS items, SUM(o.shipping_cents) AS shipping_cents
FROM customers c
JOIN orders o ON o.customer_id = c.id
JOIN per_order p ON p.order_id = o.id
GROUP BY c.id, c.name
ORDER BY c.name;
