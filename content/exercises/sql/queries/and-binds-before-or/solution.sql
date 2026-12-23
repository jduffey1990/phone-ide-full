SELECT name
FROM products
WHERE (category = 'Gear' OR category = 'Apparel') AND price_cents < 5000
ORDER BY name;
