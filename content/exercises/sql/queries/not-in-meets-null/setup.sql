CREATE TABLE customers (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT,
  city TEXT,
  referred_by INTEGER REFERENCES customers(id),
  joined_on TEXT
);
CREATE TABLE products (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  category TEXT NOT NULL,
  price_cents INTEGER NOT NULL
);
CREATE TABLE orders (
  id INTEGER PRIMARY KEY,
  customer_id INTEGER REFERENCES customers(id),
  ordered_at TEXT NOT NULL,
  status TEXT NOT NULL,
  shipping_cents INTEGER,
  coupon TEXT
);
CREATE TABLE order_items (
  id INTEGER PRIMARY KEY,
  order_id INTEGER REFERENCES orders(id),
  product_id INTEGER REFERENCES products(id),
  quantity INTEGER NOT NULL,
  unit_price_cents INTEGER NOT NULL
);

INSERT INTO customers (id, name, email, city, referred_by, joined_on) VALUES
  (1, 'Ada', 'ada@example.com', 'Denver', NULL, '2026-01-05'),
  (2, 'Grace', 'grace@example.com', 'Boulder', 1, '2026-01-20'),
  (3, 'Linus', NULL, 'Denver', 1, '2026-02-11'),
  (4, 'Dana', 'dana@example.com', NULL, 2, '2026-03-02'),
  (5, 'Ken', 'ken@example.com', 'Lakewood', NULL, '2026-03-15');
INSERT INTO products (id, name, category, price_cents) VALUES
  (1, 'Trail Mix', 'Snacks', 450),
  (2, 'Headlamp', 'Gear', 3500),
  (3, 'Water Filter', 'Gear', 4200),
  (4, 'Map Set', 'Books', 1800),
  (5, 'Rain Shell', 'Apparel', 12000),
  (6, 'Wool Socks', 'Apparel', 1800),
  (7, 'Bear Canister', 'Gear', 8000);
INSERT INTO orders (id, customer_id, ordered_at, status, shipping_cents, coupon) VALUES
  (1, 1, '2026-01-10', 'paid', 500, NULL),
  (2, 1, '2026-02-14', 'paid', 500, 'WINTER10'),
  (3, 2, '2026-02-14', 'refunded', 500, NULL),
  (4, 3, '2026-03-01', 'paid', 500, 'WINTER10'),
  (5, 3, '2026-03-01', 'pending', 0, NULL),
  (6, 3, '2026-03-20', 'paid', 0, NULL),
  (7, 5, '2026-03-28', 'paid', 500, NULL);
INSERT INTO order_items (id, order_id, product_id, quantity, unit_price_cents) VALUES
  (1, 1, 2, 1, 3500),
  (2, 1, 1, 3, 450),
  (3, 2, 6, 2, 1800),
  (4, 3, 5, 1, 12000),
  (5, 4, 3, 1, 4200),
  (6, 4, 4, 1, 1800),
  (7, 4, 1, 2, 450),
  (8, 5, 2, 1, 3500),
  (9, 6, 6, 1, 1800),
  (10, 7, 7, 1, 8000);

INSERT INTO products (id, name, category, price_cents) VALUES
  (8, 'Camp Stove', 'Gear', 5000),
  (9, 'Trail Guide', 'Books', 2000);

INSERT INTO order_items (id, order_id, product_id, quantity, unit_price_cents) VALUES
  (11, 7, NULL, 1, 300);
