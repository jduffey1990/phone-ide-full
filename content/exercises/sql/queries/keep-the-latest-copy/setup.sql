CREATE TABLE contact_imports (
  id INTEGER PRIMARY KEY,
  external_id TEXT NOT NULL,
  email TEXT,
  updated_at TEXT NOT NULL
);

INSERT INTO contact_imports (id, external_id, email, updated_at) VALUES
  (1, 'crm-100', 'ada@old.example', '2026-05-01 10:00'),
  (2, 'crm-100', 'ada@example.com', '2026-05-03 09:00'),
  (3, 'crm-200', 'ken@example.com', '2026-05-02 08:00'),
  (4, 'crm-200', 'ken@fox.dog', '2026-05-02 08:00'),
  (5, 'crm-300', 'mia@example.com', '2026-05-04 12:00'),
  (6, 'crm-100', 'ada@stale.example', '2026-05-02 11:00');
