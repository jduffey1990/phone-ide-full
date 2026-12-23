`(lo + hi) / 2` keeps a fraction, and `nums[2.5]` is `undefined`, which makes every comparison quietly false.
Floor the midpoint with `Math.floor` or `>>> 1`.
