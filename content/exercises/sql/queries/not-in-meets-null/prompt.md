This query should list the products that have never been ordered, but it returns nothing.

Some order lines have no product: gift wrap is recorded with `product_id` set to `NULL`.

Fix the query.
Columns: `name`, ordered by `name`.

Tables:

- `products(id, name, category, price_cents)`
- `order_items(id, order_id, product_id, quantity, unit_price_cents)`
