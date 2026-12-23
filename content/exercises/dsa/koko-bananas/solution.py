import math


def min_eating_speed(piles: list[int], h: int) -> int:
    def eat_bananas(k):
        if k <= 0:
            return False
        final = 0
        for pile in piles:
            final += math.ceil(pile / k)

        return final <= h

    total = max(piles)
    left, right = 1, total
    while left < right:
        middle = (left + right) // 2
        if eat_bananas(middle):
            right = middle
        else:
            left = middle + 1
    return left
