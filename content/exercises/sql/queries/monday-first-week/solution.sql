SELECT
  CASE strftime('%w', tour_date) WHEN '0' THEN 7 ELSE CAST(strftime('%w', tour_date) AS INTEGER) END AS weekday,
  COUNT(*) AS bookings
FROM bookings
GROUP BY weekday
ORDER BY weekday;
