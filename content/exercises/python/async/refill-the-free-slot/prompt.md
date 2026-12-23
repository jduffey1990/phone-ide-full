`fetch_all` keeps at most `limit` fetches in flight by working in chunks.
It is slow: one slow fetch holds up its whole chunk, even though the other slots are free.

Keep the limit, but start the next fetch as soon as any fetch finishes.
Results stay in the order of `ids`.

With `limit=2` and ids `[1, 2, 3, 4]` where fetch 1 is slow, fetch 3 should start as soon as fetch 2 is done, not after fetch 1.
