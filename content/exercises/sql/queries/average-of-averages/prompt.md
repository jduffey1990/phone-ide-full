The dashboard's "average order value" is computed below, and finance says it is too high.

Return the average total of a paid order, across all paid orders.
Columns: `avg_order_cents`.

Tables:

- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
- `order_items(id, order_id, product_id, quantity, unit_price_cents)`
