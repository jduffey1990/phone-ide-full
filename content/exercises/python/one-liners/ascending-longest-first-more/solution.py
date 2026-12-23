def ascending(nums: list[int]) -> None:
    nums.sort()


def longest_first(words: list[str]) -> None:
    words.sort(key=lambda x: len(x), reverse=True)


def alphabetical(words: list[str]) -> None:
    words.sort(key=lambda x: x.lower())
