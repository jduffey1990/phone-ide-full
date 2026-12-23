SELECT user_id, date(at) AS day
FROM events
WHERE kind = 'login'
ORDER BY user_id, day;
