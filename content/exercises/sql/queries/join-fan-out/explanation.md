Join `orders` straight to `order_items` and Ada's first order, which has two line items, becomes two rows.
Both rows carry that order's `shipping_cents`, so `SUM(o.shipping_cents)` adds its 500 twice: 1500 instead of 1000.
Linus's three-line order triples.
This is fan-out, and it never errors: the totals are just quietly too big.

The fix is to collapse the child table to one row per parent before joining.
`per_order` has exactly one row per order, so the join no longer multiplies anything.

`SUM(DISTINCT o.shipping_cents)` looks like a fix and is not: it also merges two different orders that happen to charge the same shipping.

Rule of thumb: before summing after a join, ask "one row per what?".
If the answer is finer than the column you are summing, aggregate first.
