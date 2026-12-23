def ordered(nums: list[int]) -> list[int]:
    return sorted(nums)


def high_to_low(scores: list[int]) -> list[int]:
    return sorted(scores, reverse=True)


def youngest_first(people: list[tuple[str, int]]) -> list[tuple[str, int]]:
    return sorted(people, key= lambda x: x[1])
