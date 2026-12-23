Find the customers whose total paid spend is above the average customer's total paid spend.
Only customers with at least one paid order are part of the average.

Spend is the sum of `quantity * unit_price_cents` over their paid orders' lines.

Columns: `name`, `spent_cents`, ordered by `name`.

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
- `order_items(id, order_id, product_id, quantity, unit_price_cents)`
