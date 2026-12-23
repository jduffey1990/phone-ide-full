`heapq` is a min-heap only, so push the negated distance: the largest distance becomes the smallest key and sits on top.
Tuples compare item by item, so pushing `(-dist, x, y)` orders the heap by distance and carries the coordinates along.
`heapq.nsmallest(k, points, key=...)` is the same idea in one call.
