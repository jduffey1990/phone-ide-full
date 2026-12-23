import heapq


def names_by_priority(tasks):
    h = list(tasks)
    heapq.heapify(h)
    out = []
    while h:
        out.append(heapq.heappop(h)[1])
    return out
