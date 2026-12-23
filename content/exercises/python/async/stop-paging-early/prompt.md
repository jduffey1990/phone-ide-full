`all_items` yields every item across pages 1, 2, 3, and so on, until `await fetch_page(n)` returns an empty list.

Callers often need only the first few items, yet it fetches every page before yielding anything.
Change it so a caller that stops early has fetched only the pages it needed.

With 2 items per page, a caller that takes 3 items fetches pages 1 and 2 only.
