This query should list the orders placed without a coupon, but it returns nothing.

Fix it.
Columns: `id`, `ordered_at`, ordered by `id`.

| id | ordered_at |
| --- | --- |
| 1 | 2026-01-10 |
| ... | ... |

Tables:

- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
