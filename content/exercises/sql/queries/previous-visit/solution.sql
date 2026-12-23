SELECT
  id,
  guest,
  tour_date,
  LAG(tour_date) OVER (PARTITION BY guest ORDER BY tour_date, id) AS previous_date
FROM bookings
ORDER BY id;
