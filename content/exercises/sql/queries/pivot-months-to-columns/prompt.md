Build a table with one row per customer and one column per month (January, February, March 2026), showing the shipping charged on their paid orders that month.

Every customer appears, and an empty cell is `0`.

Columns: `name`, `jan`, `feb`, `mar`, ordered by `name`.

| name | jan | feb | mar |
| --- | --- | --- | --- |
| Ada | 500 | 500 | 0 |
| ... | ... | ... | ... |

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
