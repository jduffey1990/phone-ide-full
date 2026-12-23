SELECT id, tour_date
FROM bookings
WHERE tour_date > date('2026-06-07', '-7 days')
  AND tour_date <= '2026-06-07'
ORDER BY id;
