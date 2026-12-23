from heapq import heapify, heappop, heappush, heappushpop, nlargest, nsmallest


def offer(heap: list[int], item: int) -> int:
    return heappushpop(heap, item)
