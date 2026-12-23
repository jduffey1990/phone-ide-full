SELECT t.title
FROM tours t
JOIN bookings b ON b.tour_id = t.id
GROUP BY t.id, t.title
ORDER BY t.title;
