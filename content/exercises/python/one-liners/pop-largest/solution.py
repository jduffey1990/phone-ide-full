from heapq import heapify, heappop, heappush, heappushpop, nlargest, nsmallest


def pop_largest(heap: list[int]) -> int:
    return -heappop(heap)
