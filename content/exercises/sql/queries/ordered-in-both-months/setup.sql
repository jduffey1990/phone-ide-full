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
  (1, 1, '2026-01-10', 'paid', 500, NULL),
  (2, 1, '2026-02-14', 'paid', 500, 'WINTER10'),
  (3, 2, '2026-02-14', 'refunded', 500, NULL),
  (4, 3, '2026-03-01', 'paid', 500, 'WINTER10'),
  (5, 3, '2026-03-01', 'pending', 0, NULL),
  (6, 3, '2026-03-20', 'paid', 0, NULL),
  (7, 5, '2026-03-28', 'paid', 500, NULL);

INSERT INTO orders (id, customer_id, ordered_at, status, shipping_cents, coupon) VALUES
  (8, 2, '2026-03-05', 'paid', 500, NULL),
  (9, 1, '2026-03-30', 'paid', 0, NULL);
