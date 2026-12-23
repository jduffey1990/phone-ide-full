CREATE TABLE subscribers (
  id INTEGER PRIMARY KEY,
  email TEXT
);

INSERT INTO subscribers (id, email) VALUES
  (1, 'ada@example.com'),
  (2, 'ken@example.com'),
  (3, NULL),
  (4, 'ada@example.com'),
  (5, NULL),
  (6, 'ken@example.com'),
  (7, 'ada@example.com'),
  (8, 'mia@example.com');
