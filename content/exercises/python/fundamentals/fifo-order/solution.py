from collections import Counter, defaultdict, deque


def fifo_order(arr):
    q = deque(arr)
    out = []
    while q:
        out.append(q.popleft())
    return out
