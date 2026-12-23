def first_unique_char(s: str) -> int:
    from collections import Counter

    final = Counter(s)
    for idx, char in enumerate(s):
        if final[char] == 1:
            return idx
    return -1
