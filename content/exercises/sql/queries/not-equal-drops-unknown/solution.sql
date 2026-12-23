SELECT name
FROM customers
WHERE city IS DISTINCT FROM 'Denver'
ORDER BY name;
