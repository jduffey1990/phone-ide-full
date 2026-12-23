Two `filter` calls walk the list twice and call `test` twice per item: once to keep, once to reject.
If `test` is slow, or not pure (it logs, counts, or reads a clock), that difference shows.

The reduce carries both lists as the accumulator.
Each step calls `test` once, pushes into one of the two arrays, and returns the same pair, so nothing is reallocated per item.

Rule of thumb: when one decision produces two outputs, make the decision once.
