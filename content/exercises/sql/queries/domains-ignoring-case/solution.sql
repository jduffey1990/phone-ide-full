SELECT lower(substr(email, instr(email, '@') + 1)) AS domain, COUNT(*) AS customers
FROM customers
WHERE email IS NOT NULL
GROUP BY domain
ORDER BY customers DESC, domain;
