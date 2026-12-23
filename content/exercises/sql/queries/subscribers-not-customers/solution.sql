SELECT email FROM subscribers
EXCEPT
SELECT email FROM customers
ORDER BY email;
