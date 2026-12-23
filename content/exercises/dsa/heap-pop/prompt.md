The stub holds a small binary heap class that keeps its smallest item on top, where "smallest" is decided by the comparison function it was built with.
That function takes two items and returns true when the first should come out before the second.
Pushing already works.

Popping does not: it takes the top item off the front of the underlying array and leaves the rest as they were.
Rewrite the pop method so that it removes and returns the top item and leaves a valid heap behind for the next pop.
On an empty heap it returns nothing (`None` in Python, `undefined` in TypeScript and JavaScript).

```text
Input:  push 5, 3, 8, 1, then pop four times
Output: 1, 3, 5, 8

Input:  push 42, then pop twice
Output: 42, nothing
```

A pop should cost O(log n), so sorting the array again is not the answer.
