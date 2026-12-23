from collections import Counter, defaultdict, deque, namedtuple


def top_words(words: list[str], n: int) -> list[tuple[str, int]]:
    return Counter(words).most_common(n)


from collections import Counter, defaultdict, deque, namedtuple


def winner(votes: list[str]) -> str:
    return Counter(votes).most_common(1)[0][0]
