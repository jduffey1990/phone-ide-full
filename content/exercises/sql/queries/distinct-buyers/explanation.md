After the joins there is one row per order line.
Ada bought Trail Mix in two different orders, so Trail Mix has two rows with `customer_id = 1`, plus Linus's row.
`COUNT(*)` and `COUNT(o.customer_id)` both say 3: they count lines.

`COUNT(DISTINCT o.customer_id)` builds the set of different ids in the group and counts that, so Ada is counted once and the answer is 2.

Count the id, not the name: two different customers named Sam are two buyers.

Rule of thumb: when the noun in the question ("customers", "days", "users") is coarser than the rows you have, you want `DISTINCT` on that noun's key.
