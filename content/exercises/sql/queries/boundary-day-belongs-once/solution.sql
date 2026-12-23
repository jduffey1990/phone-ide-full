SELECT b.id, b.tour_date, s.name AS season
FROM bookings b
JOIN seasons s ON s.starts_on <= b.tour_date AND b.tour_date < s.ends_on
ORDER BY b.id;
