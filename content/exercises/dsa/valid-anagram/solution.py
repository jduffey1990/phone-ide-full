from collections import defaultdict


def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    def make_map(stringy):
        mapped = defaultdict(int)
        for char in stringy:
            mapped[char] += 1
        return mapped

    return make_map(s) == make_map(t)
