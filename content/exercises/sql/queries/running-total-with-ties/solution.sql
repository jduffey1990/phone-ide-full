SELECT id, tour_date, seats, SUM(seats) OVER (ORDER BY tour_date, id) AS seats_so_far
FROM bookings
ORDER BY tour_date, id;
