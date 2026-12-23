`/` does not floor, so `(lo + hi) / 2` can be `2.5` and `nums[2.5]` is `undefined`.
Wrap it in `Math.floor`, or use `(lo + hi) >>> 1`.
