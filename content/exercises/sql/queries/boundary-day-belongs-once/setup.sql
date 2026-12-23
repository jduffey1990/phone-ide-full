CREATE TABLE guides (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  manager_id INTEGER REFERENCES guides(id)
);
CREATE TABLE tours (
  id INTEGER PRIMARY KEY,
  title TEXT NOT NULL,
  city TEXT NOT NULL,
  guide_id INTEGER REFERENCES guides(id),
  price_cents INTEGER NOT NULL
);
CREATE TABLE bookings (
  id INTEGER PRIMARY KEY,
  tour_id INTEGER NOT NULL REFERENCES tours(id),
  guest TEXT NOT NULL,
  tour_date TEXT NOT NULL,
  seats INTEGER NOT NULL,
  tip_cents INTEGER
);

CREATE TABLE seasons (
  name TEXT PRIMARY KEY,
  starts_on TEXT NOT NULL,
  ends_on TEXT NOT NULL
);

INSERT INTO guides (id, name, manager_id) VALUES
  (1, 'Rosa', NULL),
  (2, 'Omar', 1),
  (3, 'Lena', 1),
  (4, 'Theo', 2),
  (5, 'Ivy', 4);
INSERT INTO tours (id, title, city, guide_id, price_cents) VALUES
  (1, 'Red Rocks Sunrise', 'Morrison', 2, 4500),
  (2, 'Brewery Walk', 'Denver', 3, 3800),
  (3, 'Mines Ghost Tour', 'Golden', 2, 2500),
  (4, 'Union Station History', 'Denver', 4, 2000),
  (5, 'Flatirons Scramble', 'Boulder', NULL, 6000);
INSERT INTO bookings (id, tour_id, guest, tour_date, seats, tip_cents) VALUES
  (1, 1, 'Ada', '2026-06-01', 2, 1000),
  (2, 1, 'Ken', '2026-06-01', 1, NULL),
  (3, 2, 'Grace', '2026-06-02', 4, 0),
  (4, 3, 'Ada', '2026-06-03', 2, NULL),
  (5, 2, 'Mia', '2026-06-03', 1, 500),
  (6, 4, 'Linus', '2026-06-05', 3, NULL);

INSERT INTO bookings (id, tour_id, guest, tour_date, seats, tip_cents) VALUES
  (7, 3, 'Ken', '2026-05-30', 2, NULL);

INSERT INTO seasons (name, starts_on, ends_on) VALUES
  ('Spring', '2026-03-01', '2026-06-01'),
  ('Summer', '2026-06-01', '2026-09-01');
