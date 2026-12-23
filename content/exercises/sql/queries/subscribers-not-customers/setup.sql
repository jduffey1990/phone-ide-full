CREATE TABLE customers (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT,
  city TEXT,
  referred_by INTEGER REFERENCES customers(id),
  joined_on TEXT
);

CREATE TABLE subscribers (
  id INTEGER PRIMARY KEY,
  email TEXT NOT NULL
);

INSERT INTO customers (id, name, email, city, referred_by, joined_on) VALUES
  (1, 'Ada', 'ada@example.com', 'Denver', NULL, '2026-01-05'),
  (2, 'Grace', 'grace@example.com', 'Boulder', 1, '2026-01-20'),
  (3, 'Linus', NULL, 'Denver', 1, '2026-02-11'),
  (4, 'Dana', 'dana@example.com', NULL, 2, '2026-03-02'),
  (5, 'Ken', 'ken@example.com', 'Lakewood', NULL, '2026-03-15');

INSERT INTO subscribers (id, email) VALUES
  (1, 'ada@example.com'),
  (2, 'river@example.com'),
  (3, 'sky@example.com'),
  (4, 'river@example.com'),
  (5, 'ken@example.com');
