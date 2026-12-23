CREATE TABLE products (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  category TEXT NOT NULL,
  price_cents INTEGER NOT NULL
);

INSERT INTO products (id, name, category, price_cents) VALUES
  (1, 'Trail Mix', 'Snacks', 450),
  (2, 'Headlamp', 'Gear', 3500),
  (3, 'Water Filter', 'Gear', 4200),
  (4, 'Map Set', 'Books', 1800),
  (5, 'Rain Shell', 'Apparel', 12000),
  (6, 'Wool Socks', 'Apparel', 1800),
  (7, 'Bear Canister', 'Gear', 8000);

INSERT INTO products (id, name, category, price_cents) VALUES
  (8, 'Camp Stove', 'Gear', 5000),
  (9, 'Trail Guide', 'Books', 2000);
