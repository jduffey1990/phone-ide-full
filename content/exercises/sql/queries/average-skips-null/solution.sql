SELECT t.title, AVG(COALESCE(b.tip_cents, 0)) AS avg_tip_cents
FROM tours t
JOIN bookings b ON b.tour_id = t.id
GROUP BY t.id, t.title
ORDER BY t.title;
