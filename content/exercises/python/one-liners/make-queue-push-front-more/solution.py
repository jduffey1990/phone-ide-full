from collections import Counter, defaultdict, deque, namedtuple


def make_queue(arr):
    return deque(arr)


def push_front(q, x):
    q.appendleft(x)


def pop_front(q):
    return q.popleft()


def rotate_right(arr, k):
    d = deque(arr)
    d.rotate(k)
    return list(d)


def last_n_of_stream(iterable, n):
    return list(deque(iterable, maxlen=n))
