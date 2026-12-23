`heapq` works on a plain list and is a min-heap only: `heappush`, `heappop`, and `heap[0]` to look at the smallest.
For a max-heap, push negated values and negate again on the way out.
`heapq.nlargest(k, nums)[-1]` is the same idea in one call.
