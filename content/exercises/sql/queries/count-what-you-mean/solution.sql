SELECT
  COUNT(*) AS customers,
  COUNT(email) AS with_email,
  COUNT(DISTINCT city) AS cities
FROM customers;
