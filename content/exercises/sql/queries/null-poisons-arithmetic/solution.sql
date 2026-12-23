SELECT b.id, b.seats * t.price_cents + COALESCE(b.tip_cents, 0) AS paid_cents
FROM bookings b
JOIN tours t ON t.id = b.tour_id
ORDER BY b.id;
