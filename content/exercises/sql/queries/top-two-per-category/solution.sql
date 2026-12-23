WITH ranked AS (
  SELECT
    category,
    name,
    price_cents,
    ROW_NUMBER() OVER (PARTITION BY category ORDER BY price_cents DESC, name) AS rn
  FROM products
)
SELECT category, name
FROM ranked
WHERE rn <= 2
ORDER BY category, price_cents DESC, name;
