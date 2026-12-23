SELECT p.name, COUNT(DISTINCT o.customer_id) AS buyers
FROM products p
JOIN order_items i ON i.product_id = p.id
JOIN orders o ON o.id = i.order_id
GROUP BY p.id, p.name
ORDER BY p.name;
