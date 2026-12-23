For each customer who has ordered, report how many items they bought in total and how much shipping they were charged in total.

Shipping is charged once per order.
Ada has two orders with $5 shipping each, so her shipping is `1000`.

Columns: `name`, `items`, `shipping_cents`, ordered by `name`.

| name | items | shipping_cents |
| --- | --- | --- |
| Ada | 6 | 1000 |
| ... | ... | ... |

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
- `order_items(id, order_id, product_id, quantity, unit_price_cents)`
