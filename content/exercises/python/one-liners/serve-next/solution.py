from collections import Counter, defaultdict, deque, namedtuple


def serve_next(queue: deque) -> str:
    return queue.popleft()
