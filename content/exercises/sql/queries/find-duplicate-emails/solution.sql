SELECT lower(trim(email)) AS email, COUNT(*) AS accounts
FROM customers
WHERE email IS NOT NULL
GROUP BY lower(trim(email))
HAVING COUNT(*) > 1
ORDER BY email;
