SELECT email, COUNT(*) AS accounts
FROM customers
GROUP BY email
HAVING COUNT(*) > 1
ORDER BY email;
