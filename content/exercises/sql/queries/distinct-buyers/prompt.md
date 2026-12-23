For each product that has sold, how many different customers bought it?
A customer who bought the same product in two orders counts once.

Columns: `name`, `buyers`, ordered by `name`.

Tables:

- `products(id, name, category, price_cents)`
- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
- `order_items(id, order_id, product_id, quantity, unit_price_cents)`
