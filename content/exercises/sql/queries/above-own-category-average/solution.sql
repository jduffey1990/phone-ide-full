SELECT p.name, p.category
FROM products p
WHERE p.price_cents > (
  SELECT AVG(q.price_cents)
  FROM products q
  WHERE q.category = p.category
)
ORDER BY p.name;
