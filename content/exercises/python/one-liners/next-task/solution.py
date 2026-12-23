from heapq import heapify, heappop, heappush, heappushpop, nlargest, nsmallest


def next_task(heap: list[int]) -> int:
    return heappop(heap)
