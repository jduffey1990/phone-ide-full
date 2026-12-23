SELECT name, DENSE_RANK() OVER (ORDER BY price_cents DESC) AS price_rank
FROM products
ORDER BY price_rank, name;
