SELECT b.id
FROM bookings b
JOIN tours t ON t.id = b.tour_id
ORDER BY b.id;
