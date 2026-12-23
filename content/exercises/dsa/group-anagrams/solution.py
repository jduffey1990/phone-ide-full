from collections import defaultdict


def group_anagrams(words: list[str]) -> list[list[str]]:
    buckets = defaultdict(list)
    for w in words:
        buckets["".join(sorted(w))].append(w)
    groups = [sorted(g) for g in buckets.values()]
    groups.sort(key=lambda g: g[0])
    return groups
