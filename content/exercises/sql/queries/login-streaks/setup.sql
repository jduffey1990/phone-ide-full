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
  (2, 'Ken', '2026-05-28', 'free');

INSERT INTO events (id, user_id, kind, at) VALUES
  (1, 1, 'login', '2026-06-01 08:15'),
  (2, 1, 'login', '2026-06-02 09:00'),
  (3, 1, 'login', '2026-06-02 18:30'),
  (4, 1, 'login', '2026-06-03 07:45'),
  (5, 1, 'login', '2026-06-05 12:00'),
  (6, 1, 'login', '2026-06-06 12:10'),
  (7, 2, 'login', '2026-06-02 10:00'),
  (8, 2, 'view', '2026-06-03 10:05'),
  (9, 2, 'login', '2026-06-04 21:00'),
  (10, 2, 'login', '2026-06-05 06:30'),
  (11, 2, 'login', '2026-06-06 22:15');
