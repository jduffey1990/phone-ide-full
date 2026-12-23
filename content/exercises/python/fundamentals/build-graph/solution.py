from collections import Counter, defaultdict, deque


def build_graph(edges):
    g = defaultdict(list)
    for a, b in edges:
        g[a].append(b)
        g[b].append(a)
    return g
