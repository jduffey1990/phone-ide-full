`collections.Counter` returns 0 for a key it has never seen, without storing it, so characters of `s` that are not in `t` need no special case.
Their count simply goes negative, which reads as surplus.
