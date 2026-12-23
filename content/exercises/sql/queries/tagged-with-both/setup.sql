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
CREATE TABLE tags (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL UNIQUE
);

CREATE TABLE tour_tags (
  tour_id INTEGER NOT NULL REFERENCES tours(id),
  tag_id INTEGER NOT NULL REFERENCES tags(id),
  PRIMARY KEY (tour_id, tag_id)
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

INSERT INTO tags (id, name) VALUES
  (1, 'family'),
  (2, 'outdoor'),
  (3, 'evening'),
  (4, 'history');

INSERT INTO tour_tags (tour_id, tag_id) VALUES
  (1, 1), (1, 2),
  (2, 3),
  (3, 1), (3, 3), (3, 4),
  (4, 1), (4, 4),
  (5, 1), (5, 2);
