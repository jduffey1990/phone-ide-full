Store a `(stored_at, value)` tuple and test `entry is not None`: the tuple is never `None`, even when the value inside it is.
`self.entries.get(url) or ...` on the bare value would refetch every `[]`, `0` and `None`.
`time.monotonic` is the clock to pass in production.
