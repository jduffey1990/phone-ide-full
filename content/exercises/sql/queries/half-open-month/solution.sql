SELECT id, ordered_at
FROM orders
WHERE ordered_at >= '2026-02-01' AND ordered_at < '2026-03-01'
ORDER BY id;
