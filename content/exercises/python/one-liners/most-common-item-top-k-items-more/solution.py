from collections import Counter, defaultdict, deque, namedtuple


def most_common_item(arr):
    return Counter(arr).most_common(1)[0][0]


def top_k_items(arr, k):
    return [x for x, _ in Counter(arr).most_common(k)]


def word_frequencies(text):
    return Counter(text.lower().split())
