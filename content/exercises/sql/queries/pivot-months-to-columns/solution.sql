SELECT
  c.name,
  SUM(CASE WHEN substr(o.ordered_at, 1, 7) = '2026-01' THEN o.shipping_cents ELSE 0 END) AS jan,
  SUM(CASE WHEN substr(o.ordered_at, 1, 7) = '2026-02' THEN o.shipping_cents ELSE 0 END) AS feb,
  SUM(CASE WHEN substr(o.ordered_at, 1, 7) = '2026-03' THEN o.shipping_cents ELSE 0 END) AS mar
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id AND o.status = 'paid'
GROUP BY c.id, c.name
ORDER BY c.name;
