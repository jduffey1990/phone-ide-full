from collections import Counter, defaultdict, deque, namedtuple


def counts_with_get(arr):
    d = {}
    for x in arr:
        d[x] = d.get(x, 0) + 1
    return d


def group_by_first_letter(words):
    g = defaultdict(list)
    for w in words:
        g[w[0]].append(w)
    return g
