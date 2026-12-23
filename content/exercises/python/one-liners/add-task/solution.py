from heapq import heapify, heappop, heappush, heappushpop, nlargest, nsmallest


def add_task(heap: list[int], item: int) -> None:
    heappush(heap, item)
