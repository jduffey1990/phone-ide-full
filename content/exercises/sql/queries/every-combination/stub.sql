WITH days(day) AS (
  VALUES ('2026-06-01'), ('2026-06-02'), ('2026-06-03')
)
SELECT t.title
FROM tours t
WHERE t.city = 'Denver'
ORDER BY t.title;
