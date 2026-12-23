List the customers who have bought at least one product in the Gear category, each once.

Columns: `name`, ordered by `name`.

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
- `products(id, name, category, price_cents)`
- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
- `order_items(id, order_id, product_id, quantity, unit_price_cents)`
