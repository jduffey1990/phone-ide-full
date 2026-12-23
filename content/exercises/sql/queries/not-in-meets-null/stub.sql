SELECT p.name
FROM products p
WHERE p.id NOT IN (SELECT i.product_id FROM order_items i)
ORDER BY p.name;
