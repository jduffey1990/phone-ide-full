from collections import Counter, defaultdict, deque, namedtuple


def combined_stock(a: dict[str, int], b: dict[str, int]) -> dict[str, int]:
    return Counter(a) + Counter(b)


from collections import Counter, defaultdict, deque, namedtuple


def remaining_stock(stock: dict[str, int], sold: dict[str, int]) -> dict[str, int]:
    return Counter(stock) - Counter(sold)
