WITH RECURSIVE days(day) AS (
  SELECT '2026-06-01'
  UNION ALL
  SELECT date(day, '+1 day') FROM days WHERE day < '2026-06-07'
)
SELECT d.day, COUNT(b.id) AS bookings
FROM days d
LEFT JOIN bookings b ON b.tour_date = d.day
GROUP BY d.day
ORDER BY d.day;
