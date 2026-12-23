from heapq import heapify, heappop, heappush, heappushpop, nlargest, nsmallest


def cheapest(items: list[tuple[str, int]], k: int) -> list[tuple[str, int]]:
    return nsmallest(k, items, key=lambda item: item[1])
