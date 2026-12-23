from collections import Counter, defaultdict, deque, namedtuple


def letter_counts(word: str) -> dict[str, int]:
    return Counter(word)
