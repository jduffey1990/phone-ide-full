def longest_balanced(bits: list[int]) -> int:
    first_seen = {0: -1}
    balance = 0
    best = 0
    for i, bit in enumerate(bits):
        balance += 1 if bit else -1
        if balance in first_seen:
            best = max(best, i - first_seen[balance])
        else:
            first_seen[balance] = i
    return best
