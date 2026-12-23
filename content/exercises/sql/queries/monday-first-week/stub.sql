SELECT strftime('%w', tour_date) AS weekday, COUNT(*) AS bookings
FROM bookings
GROUP BY weekday
ORDER BY weekday;
