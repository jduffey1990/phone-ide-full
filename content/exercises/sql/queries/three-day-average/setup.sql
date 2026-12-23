CREATE TABLE daily_revenue (
  day TEXT PRIMARY KEY,
  revenue_cents INTEGER NOT NULL
);

INSERT INTO daily_revenue (day, revenue_cents) VALUES
  ('2026-06-01', 100),
  ('2026-06-02', 200),
  ('2026-06-03', 600),
  ('2026-06-04', 100),
  ('2026-06-05', 400),
  ('2026-06-06', 500),
  ('2026-06-07', 0);
