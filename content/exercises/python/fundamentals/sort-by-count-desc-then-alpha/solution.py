from collections import Counter, defaultdict, deque


def sort_by_count_desc_then_alpha(words):
    return sorted(Counter(words).items(), key=lambda kv: (-kv[1], kv[0]))
