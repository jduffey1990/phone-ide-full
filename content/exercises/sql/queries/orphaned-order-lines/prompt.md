Foreign keys were not enforced on this database for a while, and some order lines now point at orders or products that no longer exist.

List those broken lines.
Gift-wrap lines have `product_id` set to `NULL` on purpose, and they are not broken.

Columns: `id`, ordered by `id`.

Tables:

- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
- `products(id, name, category, price_cents)`
- `order_items(id, order_id, product_id, quantity, unit_price_cents)`
