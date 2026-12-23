SELECT
  name,
  CASE
    WHEN price_cents >= 5000 THEN 'premium'
    WHEN price_cents >= 2000 THEN 'mid'
    ELSE 'budget'
  END AS band
FROM products
ORDER BY name;
