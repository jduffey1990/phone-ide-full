from collections import Counter, defaultdict, deque, namedtuple


def by_first_letter(words: list[str]) -> dict[str, list[str]]:
    groups = defaultdict(list)
    for word in words:
        groups[word[0]].append(word)
    return groups


from collections import Counter, defaultdict, deque, namedtuple


def spend_by_category(purchases: list[tuple[str, int]]) -> dict[str, int]:
    spent = defaultdict(int)
    for category, amount in purchases:
        spent[category] += amount
    return spent
