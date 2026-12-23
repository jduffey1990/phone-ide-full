Report each customer's total shipping paid.
Two different customers can have the same name, and each must get their own row.

Columns: `id`, `name`, `shipping_cents`, ordered by `id`.
Only customers with orders appear.

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
