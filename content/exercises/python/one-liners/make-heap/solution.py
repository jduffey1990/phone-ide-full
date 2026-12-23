from heapq import heapify, heappop, heappush, heappushpop, nlargest, nsmallest


def make_heap(nums: list[int]) -> None:
    heapify(nums)
