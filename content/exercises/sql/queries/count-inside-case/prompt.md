For each month, count the paid orders and the refunded orders.
Pending orders count toward neither.

Columns: `month` (like `2026-02`), `paid`, `refunded`, ordered by `month`.

| month | paid | refunded |
| --- | --- | --- |
| 2026-01 | 1 | 0 |
| ... | ... | ... |

Tables:

- `orders(id, customer_id, ordered_at, status, shipping_cents, coupon)`
