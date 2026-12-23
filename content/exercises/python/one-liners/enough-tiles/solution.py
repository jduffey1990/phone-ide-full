from collections import Counter


def can_spell(word: str, tiles: str) -> bool:
    return Counter(word) <= Counter(tiles)
