SELECT
  name,
  LAST_VALUE(name) OVER (
    PARTITION BY category
    ORDER BY price_cents
  ) AS priciest_in_category
FROM products
ORDER BY name;
