SELECT
  name,
  LAST_VALUE(name) OVER (
    PARTITION BY category
    ORDER BY price_cents
    ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
  ) AS priciest_in_category
FROM products
ORDER BY name;
