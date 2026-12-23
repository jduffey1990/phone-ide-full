For every customer, count their paid orders.
Customers with no paid orders, including those who never ordered, must show `0`.

Columns: `name`, `paid_orders`, ordered by `name`.

| name | paid_orders |
| --- | --- |
| Ada | 2 |
| Dana | 0 |
| Grace | 0 |
| ... | ... |

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
