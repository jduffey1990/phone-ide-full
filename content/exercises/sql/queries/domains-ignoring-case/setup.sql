CREATE TABLE customers (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT,
  city TEXT,
  referred_by INTEGER REFERENCES customers(id),
  joined_on TEXT
);

INSERT INTO customers (id, name, email, city, referred_by, joined_on) VALUES
  (1, 'Ada', 'ada@Example.com', 'Denver', NULL, '2026-01-05'),
  (2, 'Grace', 'grace@example.com', 'Boulder', 1, '2026-01-20'),
  (3, 'Linus', 'linus@kernel.org', 'Denver', 1, '2026-02-11'),
  (4, 'Dana', NULL, NULL, 2, '2026-03-02'),
  (5, 'Ken', 'ken@KERNEL.ORG', 'Lakewood', NULL, '2026-03-15'),
  (6, 'Mia', 'mia@example.com', 'Golden', 3, '2026-04-01'),
  (7, 'Sol', 'sol@fox.dog', 'Denver', NULL, '2026-04-09');
