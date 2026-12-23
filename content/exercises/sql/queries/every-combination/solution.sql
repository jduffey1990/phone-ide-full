WITH days(day) AS (
  VALUES ('2026-06-01'), ('2026-06-02'), ('2026-06-03')
)
SELECT t.title, d.day, COALESCE(SUM(b.seats), 0) AS seats
FROM tours t
CROSS JOIN days d
LEFT JOIN bookings b ON b.tour_id = t.id AND b.tour_date = d.day
WHERE t.city = 'Denver'
GROUP BY t.id, t.title, d.day
ORDER BY t.title, d.day;
