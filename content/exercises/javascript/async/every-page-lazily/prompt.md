`allItems(fetchPage)` yields every item across every page, one item at a time, for use with `for await`.

`fetchPage(cursor)` resolves to `{ items, next }`.
Start with cursor `null`; keep going with each page's `next` until it is `null`.

A consumer that stops after a few items must not cause more pages to be fetched than it needed.
