CREATE TABLE customers (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT,
  city TEXT,
  referred_by INTEGER REFERENCES customers(id),
  joined_on TEXT
);

INSERT INTO customers (id, name, email, city, referred_by, joined_on) VALUES
  (1, 'Ada', 'ada@example.com', 'Denver', NULL, '2026-01-05'),
  (2, 'Ada L', ' Ada@Example.com', 'Denver', NULL, '2026-02-09'),
  (3, 'Grace', 'grace@example.com', 'Boulder', 1, '2026-01-20'),
  (4, 'Linus', NULL, 'Denver', 1, '2026-02-11'),
  (5, 'Dana', NULL, NULL, 2, '2026-03-02'),
  (6, 'Ken', 'ken@example.com', 'Lakewood', NULL, '2026-03-15'),
  (7, 'Ken', 'KEN@example.com ', 'Lakewood', NULL, '2026-04-01'),
  (8, 'Kenneth', 'ken@example.com', 'Lakewood', NULL, '2026-04-02');
