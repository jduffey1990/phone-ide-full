SELECT c.name, r.name AS referred_by_name
FROM customers c
LEFT JOIN customers r ON r.id = c.referred_by
ORDER BY c.name;
