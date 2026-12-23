Find the customers who have never completed a paid order.
That covers people who never ordered and people whose orders were all refunded or pending.

Columns: `name`, ordered by `name`.

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
