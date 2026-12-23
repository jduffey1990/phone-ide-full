SELECT i.id
FROM order_items i
LEFT JOIN orders o ON o.id = i.order_id
LEFT JOIN products p ON p.id = i.product_id
WHERE o.id IS NULL
   OR (i.product_id IS NOT NULL AND p.id IS NULL)
ORDER BY i.id;
