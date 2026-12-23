SELECT id, ordered_at
FROM orders
WHERE coupon IS NULL
ORDER BY id;
