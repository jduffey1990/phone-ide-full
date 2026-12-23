CREATE TABLE customers (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT,
  city TEXT,
  referred_by INTEGER REFERENCES customers(id),
  joined_on TEXT
);
CREATE TABLE orders (
  id INTEGER PRIMARY KEY,
  customer_id INTEGER REFERENCES customers(id),
  ordered_at TEXT NOT NULL,
  status TEXT NOT NULL,
  shipping_cents INTEGER,
  coupon TEXT
);

INSERT INTO customers (id, name, email, city, referred_by, joined_on) VALUES
  (1, 'Ada', 'ada@example.com', 'Denver', NULL, '2026-01-05'),
  (2, 'Grace', 'grace@example.com', 'Boulder', 1, '2026-01-20'),
  (3, 'Linus', NULL, 'Denver', 1, '2026-02-11'),
  (4, 'Dana', 'dana@example.com', NULL, 2, '2026-03-02'),
  (5, 'Ken', 'ken@example.com', 'Lakewood', NULL, '2026-03-15');

INSERT INTO orders (id, customer_id, ordered_at, status, shipping_cents, coupon) VALUES
  (1, 1, '2025-01-08 10:00', 'paid', 500, NULL),
  (2, 2, '2025-01-19 14:20', 'paid', 500, NULL),
  (3, 1, '2025-12-02 09:15', 'paid', 0, NULL),
  (4, 3, '2026-01-10 08:00', 'paid', 500, NULL),
  (5, 5, '2026-01-21 17:40', 'refunded', 500, NULL),
  (6, 3, '2026-02-14 12:00', 'paid', 0, NULL);
