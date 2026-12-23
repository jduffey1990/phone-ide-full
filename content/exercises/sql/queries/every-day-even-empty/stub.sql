SELECT tour_date AS day, COUNT(*) AS bookings
FROM bookings
WHERE tour_date BETWEEN '2026-06-01' AND '2026-06-07'
GROUP BY tour_date
ORDER BY day;
