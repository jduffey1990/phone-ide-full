SELECT strftime('%Y-%m', signed_up_on) AS cohort, COUNT(*) AS users
FROM users
GROUP BY cohort
ORDER BY cohort;
