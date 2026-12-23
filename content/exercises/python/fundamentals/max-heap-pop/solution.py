import heapq


def max_heap_pop(arr):
    h = [-x for x in arr]
    heapq.heapify(h)
    return -heapq.heappop(h)
