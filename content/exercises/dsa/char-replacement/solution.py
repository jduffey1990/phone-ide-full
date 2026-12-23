from collections import defaultdict


def character_replacement(s: str, k: int) -> int:
    check = defaultdict(int)
    most_seen = 0
    left = 0
    best = 0

    for right in range(len(s)):
        check[s[right]] += 1
        most_seen = max(most_seen, check[s[right]])

        if (right - left + 1) - most_seen > k:
            check[s[left]] -= 1
            left += 1

        best = max(best, right - left + 1)

    return best
