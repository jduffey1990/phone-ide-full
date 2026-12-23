Talking points:
  - Half-open range on date_joined keeps the filter sargable (index-usable).
  - Group on the formatted expression; the alias is fine in SQLite/MySQL/PG.
  - Swap strftime for DATE_FORMAT(date_joined, '%Y-%m') in MySQL or
    TO_CHAR(date_joined, 'YYYY-MM') in PostgreSQL. Nothing else changes.
  - The alias month can be used in GROUP BY and ORDER BY, but not in WHERE.
  - COUNT(*) counts rows and COUNT(id) counts non-null ids. They agree here.
  - ASC is the default order. Writing it anyway shows the spec was read.
