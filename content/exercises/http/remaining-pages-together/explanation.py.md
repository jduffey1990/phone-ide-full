`range(page_size, count, page_size)` is the list of remaining offsets, and it stops before `count` by definition.
`asyncio.gather` returns the pages in argument order regardless of finish order, so flattening `(first, *rest)` gives the names in order.
