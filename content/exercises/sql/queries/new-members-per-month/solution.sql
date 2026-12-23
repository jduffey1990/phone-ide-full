SELECT
    strftime('%Y-%m', date_joined) AS month,
    COUNT(*)                        AS total_members
FROM members
WHERE date_joined >= '2017-01-01'
  AND date_joined <  '2018-01-01'
GROUP BY month
ORDER BY month ASC;
