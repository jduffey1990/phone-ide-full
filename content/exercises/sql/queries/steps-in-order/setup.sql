CREATE TABLE users (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  signed_up_on TEXT NOT NULL,
  plan TEXT
);
CREATE TABLE events (
  id INTEGER PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  kind TEXT NOT NULL,
  at TEXT NOT NULL
);

INSERT INTO users (id, name, signed_up_on, plan) VALUES
  (1, 'Ada', '2026-05-20', 'pro'),
  (2, 'Ken', '2026-05-28', 'free'),
  (3, 'Mia', '2026-05-29', 'free'),
  (4, 'Sam', '2026-05-30', 'pro');

INSERT INTO events (id, user_id, kind, at) VALUES
  (1, 1, 'view', '2026-06-01 09:00'),
  (2, 1, 'view', '2026-06-01 09:02'),
  (3, 1, 'cart', '2026-06-01 09:05'),
  (4, 1, 'purchase', '2026-06-01 09:10'),
  (5, 2, 'view', '2026-06-01 10:00'),
  (6, 2, 'cart', '2026-06-01 10:04'),
  (7, 3, 'purchase', '2026-06-01 11:00'),
  (8, 4, 'cart', '2026-06-01 12:00'),
  (9, 4, 'view', '2026-06-01 12:05'),
  (10, 4, 'purchase', '2026-06-01 12:10');
