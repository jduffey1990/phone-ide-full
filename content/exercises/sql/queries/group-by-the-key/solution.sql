SELECT c.id, c.name, SUM(o.shipping_cents) AS shipping_cents
FROM customers c
JOIN orders o ON o.customer_id = c.id
GROUP BY c.id, c.name
ORDER BY c.id;
