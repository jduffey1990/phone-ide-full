Find the customers who placed at least one order in February 2026 and at least one in March 2026.

Columns: `id`, `name`, ordered by `id`.

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
