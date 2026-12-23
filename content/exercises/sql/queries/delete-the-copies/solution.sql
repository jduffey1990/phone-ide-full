DELETE FROM subscribers
WHERE EXISTS (
  SELECT 1
  FROM subscribers older
  WHERE older.email = subscribers.email
    AND older.id < subscribers.id
);

SELECT id, email FROM subscribers ORDER BY id;
