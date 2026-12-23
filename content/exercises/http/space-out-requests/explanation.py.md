Between two `await`s nothing else runs, so `slot = max(now, self.next_slot)` followed by `self.next_slot = slot + self.interval` is atomic without a lock.
Starting `next_slot` at `float("-inf")` makes the first caller's `max` pick `now` with no special case.
`time.monotonic` is the clock to pass in production.
