from heapq import heapify, heappop, heappush, heappushpop, nlargest, nsmallest


def top_three(nums: list[int]) -> list[int]:
    return nlargest(3, nums)
