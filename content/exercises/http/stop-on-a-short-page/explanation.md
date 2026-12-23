With page-number pagination the server cuts the collection into slices of the page size.
Every page before the last is full by construction, so the first page with fewer items than the page size has to be the last one.
Looping "until a page is empty" works, but always spends one extra round trip on an empty page.

The edge case is a total that is an exact multiple of the page size: the last real page is full, so the client cannot tell it apart from a middle page, and the empty request is unavoidable.
Some APIs send a total count, a `next` cursor or a `Link` header to remove even that.

Page numbers also have a correctness problem that cursors avoid: if rows are inserted while you page, items shift between pages and you can skip or repeat one.

Rule of thumb: stop on a page shorter than the page size, and prefer cursors when the data changes under you.
