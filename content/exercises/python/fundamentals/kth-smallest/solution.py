import heapq


def kth_smallest(arr, k):
    return heapq.nsmallest(k, arr)[-1]
