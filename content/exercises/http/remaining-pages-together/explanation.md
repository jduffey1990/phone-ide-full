Following `next` links is inherently sequential: you cannot ask for page 3 until page 2 tells you where it is.
With offset pagination and a `count`, that dependency disappears after the first response.
Page `k` starts at `k * page size`, so the remaining offsets are the page size, twice the page size, and so on, for as long as the offset is below `count`.

"Below `count`" is exactly the "no empty page" rule: with 200 entries at 100 per page the only remaining offset is 100, never 200.
Counting pages with a division and a round-up is where off-by-one bugs live; stepping an offset while it is below the count cannot overshoot.

Requests sent together finish in any order, so collect the pages by position, not by arrival, before flattening them into names.

Trade-offs: the count can change between requests, so a row inserted mid-way can shift items across pages, and a very large count should go through a concurrency limit so you do not open hundreds of requests at once.

Rule of thumb: sequential when each page tells you the next, parallel when the first page tells you all of them.
