SELECT id, ordered_at
FROM orders
WHERE coupon = NULL
ORDER BY id;
