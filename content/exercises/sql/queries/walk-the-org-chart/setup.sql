CREATE TABLE guides (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  manager_id INTEGER REFERENCES guides(id)
);

INSERT INTO guides (id, name, manager_id) VALUES
  (1, 'Rosa', NULL),
  (2, 'Omar', 1),
  (3, 'Lena', 1),
  (4, 'Theo', 2),
  (5, 'Ivy', 4);

INSERT INTO guides (id, name, manager_id) VALUES
  (6, 'Sol', 2),
  (7, 'Max', 5);
