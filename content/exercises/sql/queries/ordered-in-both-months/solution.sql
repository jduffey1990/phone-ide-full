SELECT c.id, c.name
FROM customers c
JOIN orders o ON o.customer_id = c.id
WHERE o.ordered_at >= '2026-02-01' AND o.ordered_at < '2026-03-01'
INTERSECT
SELECT c.id, c.name
FROM customers c
JOIN orders o ON o.customer_id = c.id
WHERE o.ordered_at >= '2026-03-01' AND o.ordered_at < '2026-04-01'
ORDER BY 1;
