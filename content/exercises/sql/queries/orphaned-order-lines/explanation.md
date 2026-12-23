Each `LEFT JOIN` keeps every line and fills the missing side with `NULL`, so `o.id IS NULL` marks a line whose order is gone, and `p.id IS NULL` marks a line with no matching product.

The second test alone is too eager.
A gift-wrap line has `product_id` `NULL`, so it matches no product either, and `p.id IS NULL` flags it.
The extra `i.product_id IS NOT NULL` separates "points at something missing" from "points at nothing on purpose".

SQLite only enforces foreign keys after `PRAGMA foreign_keys = ON`, per connection, which is how databases like this happen.
Postgres always enforces them once declared, but `ALTER TABLE ... ADD CONSTRAINT ... NOT VALID` skips checking old rows, and this query is how you find them before running `VALIDATE CONSTRAINT`.

Rule of thumb: an orphan check is an anti-join on each reference, guarded by "the reference is set".
