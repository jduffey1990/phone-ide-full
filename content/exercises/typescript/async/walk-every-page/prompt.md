`fetchPage(cursor)` returns `{ items, next }`. Start with `cursor = null`; `next` is the cursor for the following page, or `null` after the last one.

Yield every item from every page, in order.
Only fetch a page when the consumer gets to it: a loop that stops after the first two items must not trigger a second fetch.
