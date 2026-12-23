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
  (1, 'Ada', '2026-05-03', 'pro'),
  (2, 'Ken', '2026-05-31', 'free'),
  (3, 'Mia', '2026-05-15', 'free'),
  (4, 'Sam', '2026-06-02', 'pro'),
  (5, 'Lou', '2026-06-20', 'free');

INSERT INTO events (id, user_id, kind, at) VALUES
  (1, 1, 'login', '2026-05-03 09:00'),
  (2, 1, 'login', '2026-06-02 08:00'),
  (3, 1, 'view', '2026-06-02 08:05'),
  (4, 1, 'login', '2026-06-18 19:30'),
  (5, 2, 'login', '2026-06-01 07:15'),
  (6, 3, 'login', '2026-05-16 12:00'),
  (7, 4, 'login', '2026-07-04 10:00'),
  (8, 4, 'view', '2026-07-04 10:02'),
  (9, 5, 'login', '2026-06-21 15:00');
