For each category, show its revenue from paid orders and its percentage of all paid revenue, rounded to one decimal place.

Revenue is `quantity * unit_price_cents` on each order line.

Columns: `category`, `revenue_cents`, `pct`, ordered by `revenue_cents` highest first.

| category | revenue_cents | pct |
| --- | --- | --- |
| Gear | 15700 | 62.4 |
| ... | ... | ... |

Tables:

- `products(id, name, category, price_cents)`
- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
- `order_items(id, order_id, product_id, quantity, unit_price_cents)`
