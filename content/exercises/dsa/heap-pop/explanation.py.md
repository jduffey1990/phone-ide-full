`list.pop()` removes from the end in O(1), while `list.pop(0)` shifts every remaining item.
This is what `heapq.heappop` does for you; `heapq` has no comparison parameter, which is why a hand-written heap takes `less`.
