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
  (2, 'Sam', 'sam.lee@example.com', 'Denver', NULL, '2026-01-09'),
  (3, 'Sam', 'sam.ortiz@example.com', 'Boulder', 1, '2026-02-01'),
  (4, 'Grace', 'grace@example.com', 'Boulder', 1, '2026-02-20');

INSERT INTO orders (id, customer_id, ordered_at, status, shipping_cents, coupon) VALUES
  (1, 1, '2026-01-10', 'paid', 500, NULL),
  (2, 2, '2026-01-12', 'paid', 500, NULL),
  (3, 3, '2026-02-03', 'paid', 700, NULL),
  (4, 3, '2026-02-18', 'paid', 0, NULL),
  (5, 4, '2026-03-01', 'paid', 500, NULL);
