JavaScript has no heap in its standard library, so the solution here sorts the distinct values by count and slices off the first `k`.
That is O(m log m) for m distinct values, which is fine at this size.
Spreading a `Map` gives `[value, count]` pairs, ready to sort.
Count with `(counts.get(num) ?? 0) + 1`; a `Map` keeps `0` and negative numbers as real keys.
