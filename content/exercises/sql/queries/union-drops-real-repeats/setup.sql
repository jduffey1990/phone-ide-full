CREATE TABLE card_payments (
  id INTEGER PRIMARY KEY,
  paid_on TEXT NOT NULL,
  amount_cents INTEGER NOT NULL
);

CREATE TABLE cash_payments (
  id INTEGER PRIMARY KEY,
  paid_on TEXT NOT NULL,
  amount_cents INTEGER NOT NULL
);

INSERT INTO card_payments (id, paid_on, amount_cents) VALUES
  (1, '2026-06-01', 1500),
  (2, '2026-06-01', 2000),
  (3, '2026-06-02', 1500);

INSERT INTO cash_payments (id, paid_on, amount_cents) VALUES
  (1, '2026-06-01', 2000),
  (2, '2026-06-03', 700);
