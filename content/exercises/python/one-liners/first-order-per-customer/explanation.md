Every iteration of a dict comprehension assigns, and assigning to a key that exists replaces its value.
Going forward, the last order per customer is the survivor.
`reversed(orders)` walks the list from the end without copying it, so the first order is the last one written.

The keys come out in reverse first-seen order, which is fine here because dict equality ignores order.
If key order matters, use `if k not in d` in a loop or `setdefault`.

Rule of thumb: last write wins, so choose the direction you iterate.
