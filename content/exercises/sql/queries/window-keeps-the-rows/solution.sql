SELECT id, seats, AVG(seats) OVER (PARTITION BY tour_id) AS tour_avg_seats
FROM bookings
ORDER BY id;
