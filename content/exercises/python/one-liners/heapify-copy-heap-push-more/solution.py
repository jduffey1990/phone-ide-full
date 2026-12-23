import heapq


def heapify_copy(arr):
    h = list(arr)
    heapq.heapify(h)
    return h


def heap_push(h, x):
    heapq.heappush(h, x)


def heap_pop(h):
    return heapq.heappop(h)


def heap_peek(h):
    return h[0]


def k_largest(arr, k):
    return heapq.nlargest(k, arr)


def k_smallest(arr, k):
    return heapq.nsmallest(k, arr)
